"""Plant candidate detector: several greenness levels, a small three-class network and overlap removal.

Pure Python on CPU. Classes are 0 soil or partial plant, 1 sugar beet, 2 weed.
"""
import math, random
from operator import mul
from PIL import Image

NAME='green-levels-mlp-v1'
SETTINGS=dict(hidden=16,l2=.01,epochs=35,batch=32,rate=.004,seed=42,threshold=.55,overlap=.3)
LEVELS=((-6,2),(-3,4),(0,5),(3,8),(5,10),(9,15))

def iou(a,b):
    both=max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
    return both/((a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-both)

def groups(px,red,blue,gap):
    green={(x,y) for y in range(160) for x in range(160) if px[x,y][1]>px[x,y][0]+red and px[x,y][1]>px[x,y][2]+blue}
    near=[(a,b) for a in range(-gap,gap+1) for b in range(-gap,gap+1) if a or b]
    while green:
        # Start from the smallest pixel so results do not depend on set order.
        group=[min(green)];green.remove(group[0])
        for x,y in group:
            for a,b in near:
                p=(x+a,y+b)
                if p in green:green.remove(p);group.append(p)
        if len(group)>=8:
            xs,ys=zip(*group)
            yield min(xs)*8,min(ys)*8,(max(xs)+1)*8,(max(ys)+1)*8

def candidates(im):
    px=im.resize((160,160),Image.BOX).load();out=[]
    for red,blue in LEVELS:
        for gap in (1,2,3):
            for box in sorted(groups(px,red,blue,gap)):
                if all(iou(box,other)<.85 for other in out):out.append(box)
    return out

def features(im,box):
    a,b,c,d=map(int,box);w,h=c-a,d-b
    pixels=list(im.crop((a,b,c,d)).resize((16,16),Image.BOX).getdata())
    green=[(2*g-r-bl)/255 for r,g,bl in pixels];mean=sum(green)/256
    around=list(im.crop((int(a-w*.25),int(b-h*.25),int(c+w*.25),int(d+h*.25))).resize((12,12),Image.BOX).getdata())
    ring=[(2*g-r-bl)/255 for i,(r,g,bl) in enumerate(around) if i%12<2 or i%12>9 or i//12<2 or i//12>9]
    plant=[p for p,g in zip(pixels,green) if g>.06] or [(0,0,0)]
    rgb=[sum(p[i] for p in plant)/len(plant)/255 for i in range(3)]
    spread=[(sum((p[i]/255-rgb[i])**2 for p in plant)/len(plant))**.5 for i in range(3)]
    edges=sum(abs(green[i]-green[i+1]) for i in range(255) if i%16<15)/240
    small=[v/255 for p in im.crop((a,b,c,d)).resize((4,4),Image.BOX).getdata() for v in p]
    return [mean,max(green),(sum((g-mean)**2 for g in green)/256)**.5,*(sum(g>t for g in green)/256 for t in (.06,.12,.2)),
        edges,sum(ring)/len(ring),math.log(w/100),math.log(h/100),math.log(w*h/1e4),abs(math.log(w/h)),
        *rgb,*spread,rgb[1]-rgb[0],rgb[1]-rgb[2],float(a<=0 or b<=0 or c>=1280 or d>=1280),*small]

def examples(im,targets):
    """Label candidates by overlap. Boxes between 0.30 and 0.50 are ambiguous and left out."""
    out=[(features(im,t[1:5]),1+t[0]) for t in targets]
    for box in candidates(im):
        best,cls=max((iou(box,t[1:5]),t[0]) for t in targets)
        if best>=.5:out.append((features(im,box),1+cls))
        elif best<.3:out.append((features(im,box),0))
    return out

def scores(m,x):
    """Three class scores from standardized inputs."""
    hidden=[math.tanh(sum(map(mul,row,x))+b) for row,b in zip(m['w1'],m['b1'])]
    z=[sum(map(mul,row,hidden))+b for row,b in zip(m['w2'],m['b2'])]
    top=max(z);e=[math.exp(v-top) for v in z];total=sum(e)
    return hidden,[v/total for v in e]

def scale(m,x):
    return [max(-5.,min(5.,(v-a)/s)) for v,a,s in zip(x,m['mean'],m['std'],strict=True)]

def train(rows,settings=SETTINGS):
    n=len(rows);columns=list(zip(*(x for x,_ in rows)))
    mean=[math.fsum(c)/n for c in columns]
    std=[(math.fsum((v-a)**2 for v in c)/n)**.5+.001 for c,a in zip(columns,mean)]
    rng=random.Random(settings['seed']);d=len(mean);k=settings['hidden'];l2=settings['l2']
    m=dict(mean=mean,std=std,w1=[[rng.gauss(0,.1) for _ in range(d)] for _ in range(k)],b1=[0.]*k,
        w2=[[rng.gauss(0,.1) for _ in range(k)] for _ in range(3)],b2=[0.]*3)
    count=[sum(y==c for _,y in rows) for c in range(3)]
    if min(count)==0:raise ValueError('Every class needs an example')
    weight=[n/(3*c) for c in count]
    data=[(scale(m,x),y) for x,y in rows]
    moments=[[[0.]*len(r),[0.]*len(r)] for r in (*m['w1'],m['b1'],*m['w2'],m['b2'])]
    t=0;losses=[]
    for epoch in range(settings['epochs']):
        rng.shuffle(data);loss=0
        rate=settings['rate']*(1-epoch/settings['epochs'])
        for start in range(0,n,settings['batch']):
            part=data[start:start+settings['batch']]
            g1=[[l2*v for v in r] for r in m['w1']];g2=[[l2*v for v in r] for r in m['w2']]
            h1=[0.]*k;h2=[0.]*3
            for x,y in part:
                hidden,p=scores(m,x);w=weight[y]/len(part)
                loss-=weight[y]*math.log(max(1e-12,p[y]))
                e=[(v-(c==y))*w for c,v in enumerate(p)]
                for c in range(3):
                    h2[c]+=e[c];g2[c]=[a+e[c]*b for a,b in zip(g2[c],hidden)]
                for j,v in enumerate(hidden):
                    q=(e[0]*m['w2'][0][j]+e[1]*m['w2'][1][j]+e[2]*m['w2'][2][j])*(1-v*v)
                    h1[j]+=q;g1[j]=[a+q*b for a,b in zip(g1[j],x)]
            t+=1;f1=1-.9**t;f2=1-.999**t
            for row,grad,(first,second) in zip((*m['w1'],m['b1'],*m['w2'],m['b2']),(*g1,h1,*g2,h2),moments):
                first[:]=[.9*a+.1*g for a,g in zip(first,grad)]
                second[:]=[.999*a+.001*g*g for a,g in zip(second,grad)]
                row[:]=[v-rate*(a/f1)/((s/f2)**.5+1e-8) for v,a,s in zip(row,first,second)]
        losses.append(loss/n)
    if not math.isfinite(losses[-1]):raise ValueError('Training diverged')
    return dict(m,loss=losses,counts=count,examples=n,settings=dict(settings),features=NAME)

def detect(m,im,prepared=None,threshold=None):
    """Return (class, box, confidence, weed share), highest confidence first."""
    if m['features']!=NAME:raise ValueError('Incompatible checkpoint')
    limit=m['settings']['threshold'] if threshold is None else threshold
    found=[]
    for box,x in prepared or [(b,features(im,b)) for b in candidates(im)]:
        _,p=scores(m,scale(m,x));cls=int(p[2]>=p[1]);score=p[1+cls]
        if score>=limit:found.append((score,box,cls,p[2]/(p[1]+p[2])))
    kept=[]
    for score,box,cls,share in sorted(found,key=lambda r:(-r[0],r[1])):
        if all(iou(box,other[1])<m['settings']['overlap'] for other in kept):kept.append((cls,box,score,share))
    return kept

def matches(found,targets,threshold=.5):
    """One-to-one same-class matches: [matched, predicted, labeled] for beet and weed."""
    out=[]
    for cls in (0,1):
        used=set();mine=[f for f in found if f[0]==cls]
        for f in mine:
            best,i=max(((iou(f[1],t[1:5]),i) for i,t in enumerate(targets) if t[0]==cls and i not in used),default=(0,None))
            if best>=threshold:used.add(i)
        out.append([len(used),len(mine),sum(t[0]==cls for t in targets)])
    return out
