from pathlib import Path
import csv,hashlib,sqlite3,sys,json,runpy
sys.argv=['pilot','verify']
core=runpy.run_path('src/pilot.py')
samples=core['inspect']()
assert len(samples)==12 and sum(len(t) for _,_,t in samples)==111
for _,_,t in samples:
    for k,a,b,c,d,area in t:
        assert 0<=a<c<=1280 and 0<=b<d<=1280 and area==(c-a)*(d-b)
for path in ['../outside','C:/escape','file:stream']:
    try:core['safe'](path)
    except ValueError:continue
    raise AssertionError(path)
assert core['boxes'](b'')==[]
run=max(Path('runs').glob('*/manifest.json'),key=lambda p:p.stat().st_mtime)
m=json.loads(run.read_text())
for n,h in m['outputs'].items():assert core['sha']((run.parent/n).read_bytes())==h
db=sqlite3.connect((run.parent/'catalog.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
assert db.execute('select count(distinct parent),count(distinct split) from scene').fetchone()==(1,1)
assert db.execute('pragma integrity_check').fetchone()==('ok',)
assert m['outputs']['image_detections.csv']=='336892ee8748ebe1f32b2f546bbed8c0687c30474337d6b4ea208732a217c67c'
print(run.parent.name,'12 patches, 111 labels, 1 group, output digests PASS')
