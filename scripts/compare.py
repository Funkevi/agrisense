"""Development-only comparison. Never promote a model based on this run."""
import csv, io, json, random, runpy, sys, uuid
from pathlib import Path
from PIL import Image
sys.argv = ['pilot','compare']
g = runpy.run_path('scripts/legacy.py')
samples = g['inspect']()
batch, proposals, labels = [], [], {}
for key,jpg,targets in samples:
    photo = Image.open(io.BytesIO(jpg))
    labels[key] = targets
    for k,a,b,c,d,_ in targets:
        batch.append((g['feature'](photo,(a,b,c,d)), k))
    for box in g['proposals'](photo):
        proposals.append((key,box,g['feature'](photo,box)))
def overlap(box,row):
    a,b,c,d = box
    _,x,y,r,s,area = row
    both = max(0,min(c,r)-max(a,x))*max(0,min(d,s)-max(b,y))
    return both / (area+(c-a)*(d-b)-both)
def assess(w):
    predicted=[]
    for key,box,x in proposals:
        score=g['predict'](w,x)
        predicted.append((max(score,1-score),key,int(score>=.5),box))
    used=set()
    counts=[]
    for cls in (0,1):
        n=tp=0
        for _,key,k,box in sorted(predicted,reverse=True):
            if k!=cls:continue
            n+=1
            iou,index=max(((overlap(box,t),i) for i,t in enumerate(labels[key])
                if t[0]==k and (key,i) not in used),default=(0,None))
            if iou>=.5:
                used.add((key,index))
                tp+=1
        refs=sum(y==cls for _,y in batch)
        counts.append(dict(class_id=cls,predictions=n,references=refs,matches=tp,
            unmatched_candidates=n-tp,missed_annotations=refs-tp))
    return counts
out=g['safe']('reports/comparison-'+uuid.uuid4().hex+'.partial')
out.mkdir()
results=[]
for name,weight in [('baseline',1),('weighted',6)]:
    rng=random.Random(42)
    w=[rng.uniform(-.01,.01) for _ in batch[0][0]]
    training=[(x,k) for x,k in batch for _ in range(weight if k==0 else 1)]
    for epoch in range(1,401):
        w,loss=g['step'](w,training)
        if epoch not in (40,100,200,400):continue
        rows=assess(w)
        results.append(dict(name=name,beet_weight=weight,seed=42,epoch=epoch,weights=w,
            loss_before_update=loss,training_evaluation=rows))
        print(name,epoch,[(r['predictions'],r['matches']) for r in rows])
        if weight==1:break
(out/'study.json').write_text(json.dumps(results,indent=2))
out.rename(out.with_suffix(''))
print(out.stem)
