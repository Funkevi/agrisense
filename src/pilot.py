from pathlib import Path
import base64,csv,hashlib,io,json,os,re,sys,zipfile,math,collections,datetime,uuid,sqlite3
from PIL import Image,ImageDraw,ImageFont
root=Path(r'D:\Chatgpt projects\AgriVision-AI')
def require(test,msg):
    if not test: raise ValueError(msg)
require(Path.cwd().resolve()==root and root in Path(__file__).resolve().parents and Path(os.environ['TEMP']).resolve()==root/'.local/temp','bootstrap required')
def safe(name):
    p=root/name
    require(p.resolve()==p and p.is_relative_to(root) and all(re.fullmatch(r'[\w.-]+',s) and not s.endswith('.') and not Path(s).is_reserved() for s in p.relative_to(root).parts),'unsafe path')
    return p
def sha(data):return hashlib.sha256(data).hexdigest()
class Slice(io.BytesIO):
    def __init__(self):
        self.head=safe('data/raw/first.partial').read_bytes()+safe('data/raw/1048576-4194303.partial').read_bytes()
        self.tail=safe('data/raw/1976317156-1977317155.partial').read_bytes()
        require(len(self.head)==4194304 and len(self.tail)==1000000,'range size')
        self.pos=0
    def tell(self):return self.pos
    def seek(self,n,mode=0):
        self.pos=[0,self.pos,1977317156][mode]+n
        return self.pos
    def read(self,n=-1):
        a=self.pos
        b=min(1977317156,a+n) if n>=0 else 1977317156
        if hasattr(self,'extra') and self.start<=a<=b<=self.start+len(self.extra):
            self.pos=b
            return self.extra[a-self.start:b-self.start]
        require(0<=a<=b and (b<=len(self.head) or a>=1976317156),'missing range')
        self.pos=b
        return self.head[a:b] if b<=len(self.head) else self.tail[a-1976317156:b-1976317156]
def check(z):
    seen=set()
    for f in z.infolist():
        name=f.filename.lower()
        require(re.fullmatch(r'[\w-]+/(?:[\w-]+\.(?:jpg|txt))?',name) and name not in seen and f.file_size<5000000 and (f.external_attr>>28)!=10,'bad entry '+name)
        seen.add(name)
def boxes(data):
    result=[]
    for line in data.decode('ascii').splitlines():
        k,*xy=line.split()
        x,y,w,h=map(float,xy)
        require(k in ('0','1') and all(0<=t<=1 for t in (x,y,w,h)) and w*h>0,'bad target')
        a,b,c,d=[min(1280,max(0,v*1280)) for v in (x-w/2,y-h/2,x+w/2,y+h/2)]
        require(a<c and b<d,'invalid geometry')
        result.append([int(k),a,b,c,d,(c-a)*(d-b)])
    return result
def inspect(parent="G0022035"):
    spans={'G0022111': '440671061-446769595', 'G0022239': '1169391439-1176246815', 'G0022373': '1559329831-1565578355',"G0022153":"696300680-702154996","G0022285":"1303599879-1309678346","G0022428":"1823668849-1829588277"}
    raw=safe('data/raw/labels.zip').read_bytes()
    require(hashlib.md5(raw).hexdigest()=='8be65405e3e29420f1b16044389bab33','label checksum')
    labels=zipfile.ZipFile(io.BytesIO(raw))
    stream=Slice()
    if parent in spans:
        span=spans[parent]
        stream.start,end=map(int,span.split('-'))
        stream.extra=safe('data/raw/'+span+'.partial').read_bytes()
        require(len(stream.extra)==end-stream.start+1,'invalid span')
    photos=zipfile.ZipFile(stream)
    check(labels);check(photos)
    require(labels.read('PaimioSB2023_labels/labels.txt').splitlines()==[b'SugarBeet',b'Weed'],'class map')
    samples=[]
    for f in photos.infolist():
        key=Path(f.filename).stem
        if not key.startswith(parent+'_') or (parent=='G0022035' and f.header_offset+f.compress_size+256>len(stream.head)):continue
        path='PaimioSB2023_labels/'+key+'.txt'
        if path not in labels.NameToInfo:continue
        targets=boxes(labels.read(path))
        if not targets:continue
        jpg=photos.read(f)
        im=Image.open(io.BytesIO(jpg))
        require(im.format=='JPEG' and im.mode=='RGB' and im.size==(1280,1280) and im.getexif().get(274,1)==1,'image mismatch')
        im.load()
        samples.append((key,jpg,targets))
    require(samples,'no pairs')
    return samples
def overlay(jpg,targets):
    im=Image.open(io.BytesIO(jpg))
    draw=ImageDraw.Draw(im)
    for k,a,b,c,d,_ in targets:
        color=['#90C5FF','#FF973D'][k]
        draw.rectangle((a,b,c,d),outline=color,width=4)
        draw.text((a+4,b+3),'BW'[k],fill=color,font=ImageFont.load_default(size=23),stroke_width=2,stroke_fill='#071A33')
    return im
if __name__=='__main__' and sys.argv[1]=='inspect':
    samples=inspect()
    print([(k,len(t)) for k,j,t in samples])
    sheet=Image.new('RGB',(960,320))
    for i,(_,j,t) in enumerate(samples[:3]):sheet.paste(overlay(j,t).resize((320,320)),(320*i,0))
    sheet.save(safe('reports/preview.jpg'))

import random
def feature(im,box):
    a,b,c,d=box
    patch=im.crop((int(a),int(b),math.ceil(c),math.ceil(d))).resize((12,12))
    green=[(2*g-r-b)/255 for r,g,b in patch.getdata()]
    avg=sum(green)/len(green)
    return [1,avg,max(green),sum(v>.08 for v in green)/144,sum((v-avg)**2 for v in green)/144,(c-a)/256,(d-b)/256]+[v/255 for v in patch.resize((3,3)).tobytes()]
def predict(w,x):
    return 1/(1+math.exp(-sum(a*b for a,b in zip(w,x,strict=True))))
def step(w,batch):
    grad=[0.]*len(w)
    loss=0
    for x,y in batch:
        p=predict(w,x)
        loss-=math.log(max(1e-12,p if y else 1-p))
        for i,v in enumerate(x):grad[i]+=(p-y)*v
    require(math.isfinite(loss) and any(grad),'invalid gradient')
    return [a-.1*g/len(batch) for a,g in zip(w,grad)],loss/len(batch)
def proposals(im):
    pixels=im.resize((160,160)).load()
    green=set()
    for y in range(160):
        for x in range(160):
            r,g,b=pixels[x,y]
            if g>r+5 and g>b+10:green.add((x,y))
    while green:
        group=[green.pop()]
        for x,y in group:
            for p in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if p in green:green.remove(p);group.append(p)
        if len(group)>=10:
            xs,ys=zip(*group)
            yield min(xs)*8,min(ys)*8,(max(xs)+1)*8,(max(ys)+1)*8
def pilot():
    samples=inspect()
    require(len(samples)==12 and len(set(sha(j) for k,j,t in samples))==12,'inventory')
    out=safe('runs/'+uuid.uuid4().hex+'.partial')
    out.mkdir(parents=True)
    db=sqlite3.connect(out/'catalog.sqlite')
    db.executescript('''PRAGMA foreign_keys=ON;
    CREATE TABLE scene(id TEXT PRIMARY KEY,parent TEXT NOT NULL,sha TEXT UNIQUE,split TEXT);
    CREATE TABLE label(scene TEXT REFERENCES scene,id INTEGER,class INTEGER CHECK(class IN(0,1)),x1 REAL,y1 REAL,x2 REAL,y2 REAL,area REAL,PRIMARY KEY(scene,id));
    CREATE TABLE review(scene TEXT REFERENCES scene,id TEXT PRIMARY KEY,base INTEGER,revision INTEGER,finding TEXT,reviewed_at TEXT,conflict INTEGER);
    CREATE TABLE anomaly_mask(id TEXT PRIMARY KEY,scene TEXT REFERENCES scene,band INTEGER,source TEXT);
    CREATE TABLE observation(id TEXT PRIMARY KEY,field_id TEXT,acquired_at TEXT);
    CREATE TABLE intervention(id TEXT PRIMARY KEY,observation_id TEXT REFERENCES observation,occurred_at TEXT);''')
    batch=[];rows=[];images=[]
    for k,j,t in samples:
        db.execute('INSERT INTO scene VALUES(?,?,?,?)',(k,'G0022035',sha(j),'development'))
        im=Image.open(io.BytesIO(j))
        for i,target in enumerate(t):
            db.execute('INSERT INTO label VALUES(?,?,?,?,?,?,?,?)',(k,i,*target))
            batch.append((feature(im,target[1:5]),target[0]))
        (out/(k+'.jpg')).write_bytes(j)
        overlay(j,t).save(out/(k+'.overlay.jpg'),quality=94)
        images.append(dict(id=k,labels=t,pred=[]))
    db.commit()
    print(db.execute('select class,count(*) from label group by class').fetchall())
    db.close()
    training=inspect("G0022153")
    require(not set(sha(j) for _,j,_ in samples).intersection(sha(j) for _,j,_ in training),'duplicate parent data')
    for key,j,t in training:
        im=Image.open(io.BytesIO(j))
        batch.extend((feature(im,row[1:5]),row[0]) for row in t)
    import statistics
    mu=[0]+[statistics.mean(col) for col in list(zip(*(x for x,y in batch)))[1:]]
    sd=[1]+[max(.001,statistics.pstdev(col)) for col in list(zip(*(x for x,y in batch)))[1:]]
    def scale(x):return [max(-5,min(5,(v-m)/d)) for v,m,d in zip(x,mu,sd,strict=True)]
    print('training',collections.Counter(y for x,y in batch))
    batch=[(scale(x),y) for x,y in batch]
    rng=random.Random(42)
    w=[rng.uniform(-.01,.01) for _ in batch[0][0]]
    losses=[]
    for epoch in range(40):
        w,loss=step(w,batch)
        losses.append(loss)
    checkpoint=dict(weights=w,steps=40,seed=42,lr=.1,classes=['SugarBeet','Weed'],features="rgb-green-v2",mean=mu,std=sd,parents=["G0022035","G0022153"],loss=losses,batch=len(batch))
    path=out/'smoke.json'
    path.write_text(json.dumps(checkpoint))
    require(step(json.loads(path.read_text())['weights'],batch)==step(w,batch),'resume')
    print('CPU',len(batch),losses[0],losses[-1])
    for item,(k,j,t) in zip(images,samples):
        im=Image.open(io.BytesIO(j))
        for i,box in enumerate(proposals(im)):
            p=predict(w,scale(feature(im,box)))
            cls=int(p>=.5)
            item['pred'].append([cls,*box])
            rows.append([k+'-'+str(i),k,'G0022035',*box,checkpoint['classes'][cls],p,'development'])
    with open(out/'image_detections.csv','x',newline='') as f:
        writer=csv.writer(f)
        writer.writerow('id,image,parent,x1_px,y1_px,x2_px,y2_px,prediction,weed_score,split'.split(','))
        writer.writerows(rows)
    print('proposals',collections.Counter(r[7] for r in rows))
    page=(Path(__file__).resolve().parents[1]/'web/index.html').read_text(encoding='utf8').replace('/*SAMPLES*/[]',json.dumps(images))
    (out/'index.html').write_text(page,encoding='utf8')
    manifest=dict(schema=1,stage='pilot',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),source='Victor Bloch, Zenodo 10716274, CC BY 4.0',acquired_at=None,camera=None,crs=None,scale=None,coverage='unknown overlap; pixel edges only',code=sha(Path(__file__).read_bytes()),inputs={p.name:sha(p.read_bytes()) for p in safe('data/raw').glob('*') if p.is_file() and safe(p)==p},outputs={p.name:sha(p.read_bytes()) for p in out.iterdir()})
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2))
    out.rename(out.with_suffix(''))
    print(out.with_suffix(''))
if __name__=='__main__' and sys.argv[1]=='pilot':pilot()

