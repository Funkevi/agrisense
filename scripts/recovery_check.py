"""Interruptions: cancelled training, locked reviews, a missing photo and a second launch. Uses isolated review storage."""
import subprocess, sys, time, uuid
from pathlib import Path
source=Path('src/view.py').resolve()
__file__=str(source)
history=Path("runs");earlier={p.name for p in history.iterdir()}
work=subprocess.Popen([sys.executable,'-B','src/pilot.py','pilot'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
limit=time.monotonic()+20
while not (new:={p.name for p in history.iterdir()}-earlier):
    assert time.monotonic()<limit and work.poll() is None
    time.sleep(.05)
time.sleep(1);work.kill();work.wait()
left={p.name for p in history.iterdir()}-earlier
assert left==new and all(n.endswith('.partial') for n in left),left
print('PASS cancelled training left only an unfinished folder')
sandbox=Path.cwd()/'.local/temp'/uuid.uuid4().hex
(sandbox/'runtime').mkdir(parents=True)
code=source.read_text(encoding='utf8').replace('sys.exit(app.exec())','').replace("dbpath=root/","dbpath=sandbox/").replace("sqlite3.connect(dbpath)","sqlite3.connect(dbpath,timeout=.2)")
exec(compile(code,str(source),'exec'))
assert folder.name in earlier,'viewer must open the last completed run'
print('PASS viewer opened the last completed run')
other=subprocess.run([sys.executable,'-B','src/view.py'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=30).returncode
assert other==7,other
print('PASS second launch refused')
def saved():return db.execute('select count(*) from revisions').fetchone()[0]
blocker=sqlite3.connect(dbpath,isolation_level=None);blocker.execute('BEGIN EXCLUSIVE')
guarded(lambda:record('G0022035_b_0_0',0,0,'Weed'))
assert window.statusBar().currentMessage().startswith('Operation failed')
blocker.execute('ROLLBACK');blocker.close()
assert saved()==0
guarded(lambda:record('G0022035_b_0_0',0,0,'Weed'));assert saved()==1
print('PASS locked storage reported, retry saved once')
def finish(text):
    ok=text=='Image unavailable. Restore the run and reopen.'
    print('PASS missing photo reported' if ok else text);app.exit(0 if ok else 3)
def ready(ok):
    page.runJavaScript("data[1].id='G0022035_b_9_9';select.selectedIndex=1;render()")
    QTimer.singleShot(1200,lambda:page.runJavaScript('count.textContent',finish))
view.loadFinished.connect(ready)
QTimer.singleShot(20000,lambda:app.exit(5))
code=app.exec()
import shutil
for name in left:shutil.rmtree(history/name)
db.close();shutil.rmtree(sandbox,ignore_errors=True)
sys.exit(code)
