"""Replay a provider annotation privately. Never write into live review history."""
import ast,csv,datetime,json,sqlite3,uuid
from pathlib import Path
project=Path.cwd()
assert project.resolve()==Path(r'D:\Chatgpt projects\AgriVision-AI')
root=project/'.local'/'temp'/uuid.uuid4().hex
assert root.resolve()==root
(root/'runtime').mkdir(parents=True)
source=ast.parse(Path('src/view.py').read_text(encoding='utf8'))
parts=[n for n in source.body if isinstance(n,ast.FunctionDef) and n.name in ('record','revision','export')]
schema=next(n for n in source.body if isinstance(n,ast.Expr) and 'CREATE TABLE IF NOT EXISTS revisions' in ast.unparse(n))
exec(compile(ast.Module(body=parts,type_ignores=[]),'review-functions','exec'))
catalog=max(Path('runs').glob('*/catalog.sqlite'),key=lambda p:p.stat().st_mtime)
with sqlite3.connect(catalog.resolve().as_uri()+'?mode=ro',uri=True) as c:
    key,i,cls=c.execute('select scene,id,class from label order by scene,id limit 1').fetchone()
db=sqlite3.connect(root/'runtime/reviews.sqlite')
exec(compile(ast.Module(body=[schema],type_ignores=[]),'review-schema','exec'))
finding=['Sugar beet','Weed'][cls]
assert record(key,i,0,finding)==0
assert record(key,i,0,finding)==1
db.close()
db=sqlite3.connect(root/'runtime/reviews.sqlite')
assert revision(key,i)==1
class Output:
    def statusBar(self):return self
    def showMessage(self,text):print('Review round trip',key,i,finding)
window=Output()
export()
with open(next(root.glob('runtime/*/expert_reviews.csv'))) as f:
    rows=list(csv.DictReader(f))
assert [r['conflict'] for r in rows]==['0','1']
assert all(r['finding']==finding and r['image']==key for r in rows)
db.close()
