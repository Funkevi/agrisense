"""Development-only comparison. Never promote a model based on this run."""
import io, json, runpy, sys, uuid
from concurrent.futures import ProcessPoolExecutor
from collections import Counter
from pathlib import Path
from argparse import ArgumentParser
from PIL import Image
g = runpy.run_path('src/pilot.py')
import detector
def scan(job):
    """Low-threshold detections for ranking. The operating threshold is applied afterwards."""
    model,parent=job
    out=[]
    for key,jpg,targets in g['inspect'](parent):
        out.append((key,g['sha'](jpg),targets,detector.detect(model,Image.open(io.BytesIO(jpg)),threshold=.05)))
    return parent,out
def current(run,raw,model,split):
    """Evaluate a green-levels network. Each parent is scored separately and by split."""
    limit=model['settings']['threshold']
    parents=sorted({p for v in split.values() if isinstance(v,list) for p in v})
    if model['parents']!=split['train']:raise SystemExit('Checkpoint does not match the parent split')
    with ProcessPoolExecutor(4) as pool:scanned=dict(pool.map(scan,[(model,p) for p in parents]))
    hashes=[h for rows in scanned.values() for _,h,_,_ in rows]
    assert len(hashes)==len(set(hashes)),'repeated photo'
    def measure(names):
        rows=[r for p in names for r in scanned[p]];metrics=[]
        for cls in (0,1):
            refs=sum(t[0]==cls for _,_,ts,_ in rows for t in ts);levels=[]
            for iou in range(50,96,5):
                ranked=sorted(((f[2],key,f) for key,_,_,found in rows for f in found if f[0]==cls),key=lambda r:(-r[0],r[1],r[2][1]))
                truth={key:ts for key,_,ts,_ in rows};used=set();tp=0;curve=[]
                for n,(_,key,f) in enumerate(ranked,1):
                    best,i=max(((detector.iou(f[1],t[1:5]),i) for i,t in enumerate(truth[key]) if t[0]==cls and (key,i) not in used),default=(0,None))
                    if best>=iou/100:used.add((key,i));tp+=1
                    curve.append((tp,tp/n))
                best=[0.]*101
                for matched,precision in curve:
                    for r in range(min(100,100*matched//refs)+1):best[r]=max(best[r],precision)
                levels.append(sum(best)/101)
            hit=[detector.matches([f for f in found if f[2]>=limit],ts)[cls] for _,_,ts,found in rows]
            tp,n,_=map(sum,zip(*hit));errors=[b-c for _,b,c in hit]
            metrics.append(dict(class_id=cls,ap=levels[0],ap50_95=sum(levels)/10,predictions=n,references=refs,matches=tp,
                unmatched_candidates=n-tp,missed_annotations=refs-tp,recall=tp/refs,precision=tp/max(1,n),
                count_mae_per_patch=sum(map(abs,errors))/len(errors),count_bias_per_patch=sum(errors)/len(errors)))
        return dict(patches=len(rows),metrics=metrics)
    results={'train':measure(model['parents'])}
    held=[p for p in parents if p not in model['parents']]
    for p in held:results[p]=measure([p])
    results['all_held_out']=measure(held)
    for name,r in results.items():
        print(name,[(m['matches'],m['references'],m['predictions'],round(m['ap'],3),round(m['ap50_95'],3)) for m in r['metrics']])
    dest=g['safe']('reports/'+run+'-'+uuid.uuid4().hex+'.json')
    dest.write_text(json.dumps(dict(run=run,checkpoint_sha256=g['sha'](raw),threshold=limit,groups=results),indent=2))
    print(dest)
def overlap(box,row):
    a,b,c,d = box
    _,x,y,r,s,area = row
    both = max(0,min(c,r)-max(a,x))*max(0,min(d,s)-max(b,y))
    return both / (area+(c-a)*(d-b)-both)
def assess(w,threshold=.5):
    predicted=[]
    for key,box,x in proposals:
        score=g['predict'](w,x)
        predicted.append((max(score,1-score),key,int(score>=.5),box))
    used=set()
    counts=[]
    for cls in (0,1):
        n=tp=0; curve=[]
        for _,key,k,box in sorted(predicted,reverse=True):
            if k!=cls:continue
            n+=1
            iou,index=max(((overlap(box,t),i) for i,t in enumerate(labels[key])
                if t[0]==k and (key,i) not in used),default=(0,None))
            if iou>=threshold:
                used.add((key,index))
                tp+=1
            curve.append((tp,tp/n))
        refs=sum(y==cls for _,y in batch)
        ap=sum(max((precision for matched,precision in curve if 100*matched>=target*refs),default=0) for target in range(101))/101 if refs else None
        counts.append(dict(ap=ap,class_id=cls,predictions=n,references=refs,matches=tp,
            unmatched_candidates=n-tp,missed_annotations=refs-tp))
    return counts
if __name__=='__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--run', help='Completed run directory name. Defaults to the most recent complete run.')
    args = parser.parse_args()
    if args.run:
        directory = g['safe']('runs/' + args.run)
    else:
        directories = [p.parent for p in Path('runs').glob('*/manifest.json') if not p.parent.name.endswith('.partial')]
        directory = max(directories, key=lambda p: (p / 'manifest.json').stat().st_mtime)
    if directory.name.endswith('.partial'):
        parser.error('Choose a completed run')
    run = g['safe']('runs/' + directory.name + '/smoke.json')
    manifest = json.loads(g['safe']('runs/' + directory.name + '/manifest.json').read_bytes())
    raw = run.read_bytes()
    if g['sha'](raw) != manifest['outputs']['smoke.json']:
        parser.error('Checkpoint does not match run manifest')
    model = json.loads(raw)
    if model.get('features')==detector.NAME:
        current(directory.name,raw,model,json.loads(Path('docs/split.json').read_text()))
        raise SystemExit
    if model.get('features') != 'rgb-green-v2' or model.get('classes') != ['SugarBeet','Weed']:
        parser.error('Incompatible checkpoint features or class order')
    split=json.loads(Path('docs/split.json').read_text())
    # Runs made before 0.1.8 kept G0022285 for development.
    development=[p for p in split['train'] if p not in model['parents']]
    groups = {'train':model['parents'],'development':development,**{k:v for k,v in split.items() if isinstance(v,list) and k!='train'}}
    parents = [parent for members in groups.values() for parent in members]
    if len(parents) != len(set(parents)):
        parser.error('Parent appears in more than one group')
    seen=set()
    results={}
    for group, members in groups.items():
        batch, proposals, labels = [], [], {}
        for parent in members:
            for key,jpg,targets in g['inspect'](parent):
                h=g['sha'](jpg)
                assert h not in seen
                seen.add(h)
                photo=Image.open(io.BytesIO(jpg))
                labels[key]=targets
                batch.extend((None,t[0]) for t in targets)
                for box in g['proposals'](photo):
                    x=g['feature'](photo,box)
                    z=[max(-5,min(5,(v-m)/d)) for v,m,d in zip(x,model['mean'],model['std'],strict=True)]
                    proposals.append((key,box,z))
        results[group]=dict(patches=len(labels),metrics=assess(model['weights']))
        predicted_counts=Counter((key,int(g['predict'](model['weights'],x)>=.5)) for key,_,x in proposals)
        for cls,row in enumerate(results[group]['metrics']):
            errors=[predicted_counts[key,cls]-sum(target[0]==cls for target in targets) for key,targets in labels.items()]
            row['count_mae_per_patch']=sum(map(abs,errors))/len(errors)
            row['count_bias_per_patch']=sum(errors)/len(errors)
        levels=[assess(model['weights'],i/100) for i in range(50,96,5)]
        for i,row in enumerate(results[group]['metrics']):
            if row['references']:row['ap50_95']=sum(m[i]['ap'] for m in levels)/10
        print(group,[(r['matches'],r['references'],r['predictions'],round(r.get('ap50_95',0),4)) for r in results[group]['metrics']])
    dest=g['safe']('reports/'+run.parent.name+'-'+uuid.uuid4().hex+'.json')
    dest.write_text(json.dumps(dict(run=run.parent.name, checkpoint_sha256=g['sha'](raw), groups=results),indent=2))
    print(dest)
