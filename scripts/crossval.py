"""Leave-one-photo-out selection on training and development parents. Reserved parents are never opened."""
import io, json, runpy, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
import detector as d
PARENTS=('G0022035','G0022153','G0022285')
def load(parent):
    g=runpy.run_path('src/pilot.py');out=[]
    for _,jpg,targets in g['inspect'](parent):
        im=Image.open(io.BytesIO(jpg))
        out.append((d.examples(im,targets),[(b,d.features(im,b)) for b in d.candidates(im)],targets))
    return out
def fold(job):
    held,data,change=job
    s=dict(d.SETTINGS,**change)
    m=d.train([r for p in PARENTS if p!=held for e,_,_ in data[p] for r in e],s)
    return held,change,{t:[[sum(v) for v in zip(*c)] for c in zip(*(d.matches(d.detect(m,None,c,t),y) for _,c,y in data[held]))] for t in (.45,.5,.55,.6,.65)}
if __name__=='__main__':
    trials=[json.loads(a) for a in sys.argv[1:]] or [{}]
    with ProcessPoolExecutor(6) as pool:
        data=dict(zip(PARENTS,pool.map(load,PARENTS)))
        rows=list(pool.map(fold,[(p,data,t) for t in trials for p in PARENTS]))
    for t in trials:
        mine=[r for r in rows if r[1]==t]
        for limit in (.45,.5,.55,.6,.65):
            total=[[sum(v) for v in zip(*c)] for c in zip(*(r[2][limit] for r in mine))]
            f1=sum(2*a/max(1,b+c) for a,b,c in total)/2
            print(t,'threshold',limit,'mean F1 %.3f'%f1,'beet',total[0],'weed',total[1])
