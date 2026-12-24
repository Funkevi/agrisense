import os,sys,hashlib,json
from pathlib import Path
root=Path(r'D:\Chatgpt projects\AgriVision-AI')
if Path.cwd().resolve()!=root or Path(os.environ['TEMP']).resolve()!=root/'.local/temp':raise SystemExit(2)
os.environ['QTWEBENGINE_CHROMIUM_FLAGS']='--disable-gpu --disable-background-networking --disable-component-update --disable-breakpad --disable-disk-cache'
from PySide6.QtCore import QUrl,QTimer
from PySide6.QtWidgets import QApplication
from PySide6.QtWebEngineCore import QWebEnginePage,QWebEngineProfile,QWebEngineSettings
from PySide6.QtWebEngineWidgets import QWebEngineView
app=QApplication([])
app.setApplicationName('AgriSense')
view=QWebEngineView()
profile=QWebEngineProfile(view)
profile.setPersistentStoragePath(str(root/'runtime'))
profile.setCachePath(str(root/'.local/cache'))
profile.setHttpCacheType(QWebEngineProfile.MemoryHttpCache)
from PySide6.QtWebEngineCore import QWebEngineScript
themefile=root/'runtime/theme.txt'
if themefile.resolve()!=themefile:raise SystemExit(9)
current=themefile.read_text().strip() if themefile.exists() else 'System'
if current not in ['System','Dark','Light']:current='System'
class Page(QWebEnginePage):
    def javaScriptConsoleMessage(self,level,msg,*args):
        if msg.startswith('AgriVisionTheme:'):
            _,mode,actual=msg.split(':')
            if mode not in ['System','Dark','Light']:return
            if '--capture' not in sys.argv:
                try:themefile.write_text(mode)
                except OSError:self.runJavaScript("failure.textContent='Theme could not be saved.'")
            colors=('#071A33','#FFFFFF','#102B50') if actual=='Dark' else ('#FFFFFF','#09254A','#F2F7FF')
            app.setStyleSheet('QWidget {background:%s;color:%s} QPushButton,QComboBox {background:%s;padding:10px;min-height:24px} QPushButton:focus,QComboBox:focus {border:3px solid %s}'%(colors+(('#90C5FF' if actual=='Dark' else '#1458C8'),)))
        if msg.startswith('AgriVisionAction:'):
            action=actions.get(msg.split(':')[-1])
            if action:QTimer.singleShot(0,action)
page=Page(profile,view)
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scheme import follow_device_theme
follow_device_theme(app,page)
script=QWebEngineScript()
script.setInjectionPoint(QWebEngineScript.DocumentCreation)
script.setWorldId(QWebEngineScript.MainWorld)
script.setSourceCode('window.desktopTheme='+json.dumps(current))
page.scripts().insert(script)
view.setPage(page)
view.setWindowTitle('AgriSense')
view.resize(1150,935)
def capture(i=0):
    if i==4:app.quit();return
    window.resize(360 if i==3 else 1120,820)
    page.runJavaScript("themeBox.value='"+['Light','Light','Dark','Dark'][i]+"';themeBox.onchange()")
    page.runJavaScript("buttons["+str(i%3)+"].click()")
    def save():
        window.grab().save(str(root/'docs/images'/(['input','overview','results','mobile'][i]+'.png')))
        capture(i+1)
    QTimer.singleShot(1100,save)
if '--capture' in sys.argv:
    view.loadFinished.connect(lambda ok: QTimer.singleShot(1300,capture) if ok else app.exit(3))
    QTimer.singleShot(15000,lambda:app.exit(4))
runs=sorted((root/'runs').glob('*/manifest.json'),key=lambda p:p.stat().st_mtime)
runs=[p for p in runs if not p.parent.name.endswith('.partial')]
if runs:
    folder=runs[-1].parent
    if runs[-1].resolve()!=runs[-1] or folder.resolve()!=folder:raise SystemExit(5)
    for n,d in json.loads(runs[-1].read_text())['outputs'].items():
        p=folder/n
        if p.resolve()!=p or p.resolve().parent!=folder or p.name!=n or hashlib.sha256(p.read_bytes()).hexdigest()!=d:raise SystemExit(6)
    template=(Path(__file__).resolve().parents[1]/'web/index.html').read_text(encoding='utf8')
    before,after=template.split('/*SAMPLES*/[]')
    html=(folder/'index.html').read_text(encoding='utf8')
    payload=html.split('const data=',1)[1].split(', select=document.',1)[0]
    import re
    if not re.fullmatch(r'[0-9a-zA-Z_.,:{}" \[\]-]+',payload):raise SystemExit(11)
    if not all(re.fullmatch('G0022035_b_[0-9]+_[0-9]+',row['id']) for row in json.loads(payload)):raise SystemExit(12)
    page.setHtml(before+payload+after,QUrl.fromLocalFile(str(folder/'index.html')))
else:view.load(QUrl.fromLocalFile(str(Path(__file__).resolve().parents[1]/'web/index.html')))
import sqlite3,datetime,uuid,csv
from PySide6.QtWidgets import QMainWindow,QToolBar,QInputDialog,QMessageBox
from PySide6.QtCore import QLockFile
lock=QLockFile(str(root/'runtime/view.lock'))
if not lock.tryLock(0):raise SystemExit(7)
window=QMainWindow()
window.setWindowTitle('AgriSense')
window.setCentralWidget(view)
window.resize(1120,890)
toolbar=QToolBar()
toolbar.hide()
dbpath=root/'runtime/reviews.sqlite'
if dbpath.resolve()!=dbpath:raise SystemExit(8)
db=sqlite3.connect(dbpath)
db.execute('PRAGMA foreign_keys=ON')
db.execute('CREATE TABLE IF NOT EXISTS revisions(id TEXT PRIMARY KEY, image TEXT, label INTEGER, base INTEGER, revision INTEGER, finding TEXT, time_utc TEXT, conflict INTEGER)')
def revision(key,i):
    return db.execute('select count(*) from revisions where image=? and label=? and conflict=0',(key,i)).fetchone()[0]
def record(key,i,base,finding):
    if finding not in ('Sugar beet','Weed','Uncertain','Withdrawn') or min(i,base)<0:raise ValueError('Invalid review')
    with db:
        db.execute('BEGIN IMMEDIATE')
        conflict=int(revision(key,i)!=base)
        db.execute('INSERT INTO revisions VALUES(?,?,?,?,?,?,?,?)',(uuid.uuid4().hex,key,i,base,base+1,finding,datetime.datetime.now(datetime.timezone.utc).isoformat(),conflict))
    return conflict
def correct(pair):
    if not pair:return
    key,labels=json.loads(pair)
    opts=['#%d  %s   (%d, %d) px'%(i,['Sugar beet','Weed'][k],x,y) for i,(k,x,y,*_) in enumerate(labels)]
    choice,ok=QInputDialog.getItem(window,'Review provider label','Box and top-left corner',opts,0,False)
    if not ok:return
    i=opts.index(choice)
    base=revision(key,i)
    latest=db.execute('SELECT finding FROM revisions WHERE image=? AND label=? AND conflict=0 ORDER BY revision DESC LIMIT 1',(key,i)).fetchone()
    context=key+' '+choice+'\nPrevious: '+(latest[0] if latest else 'No review')+'\n'
    value,ok=QInputDialog.getItem(window,'Save review',context+'Revision %d · Original stays visible'%base,['Uncertain','Sugar beet','Weed'],0,False)
    if ok:window.statusBar().showMessage('Conflict retained' if record(key,i,base,value) else 'Review saved locally · original unchanged')
def export():
    rows=db.execute('SELECT * FROM revisions ORDER BY time_utc').fetchall()
    if not rows:window.statusBar().showMessage('No reviews saved');return
    dest=root/'runtime'/uuid.uuid4().hex
    dest.mkdir()
    with open(dest/'reviews.partial','x',newline='') as f:
        w=csv.writer(f)
        w.writerow('id,image,label_index,base,revision,finding,time_utc,conflict'.split(','))
        w.writerows(rows)
    (dest/'reviews.partial').rename(dest/'expert_reviews.csv')
    window.statusBar().showMessage('Saved runtime/'+dest.name+'/expert_reviews.csv')
if runs:
    toolbar.addAction('Review label',lambda:page.runJavaScript('(()=>{const d=data[select.selectedIndex];return JSON.stringify([d.id,d.labels])})()',lambda pair:guarded(lambda:correct(pair))))
    toolbar.addAction('Export reviews',export)
    toolbar.addAction('History',lambda:QMessageBox.information(window,'Latest 20 reviews','\n'.join('%s #%s v%s %s %s'%(k,i,v,f,'conflict' if c else '') for k,i,v,f,c in db.execute('select image,label,revision,finding,conflict from revisions order by time_utc desc limit 20')) or 'No saved reviews'))
def undo():
    row=db.execute("SELECT image,label,revision FROM revisions WHERE conflict=0 AND finding!='Withdrawn' AND NOT EXISTS (SELECT 1 FROM revisions r WHERE r.image=revisions.image AND r.label=revisions.label AND r.revision>revisions.revision AND r.conflict=0) ORDER BY time_utc DESC LIMIT 1").fetchone()
    if not row:window.statusBar().showMessage('No active review');return
    if QMessageBox.question(window,'Undo review','Withdraw %s #%s?'%row[:2])==QMessageBox.Yes:
        conflict=record(*row,'Withdrawn')
        window.statusBar().showMessage('Conflict retained. Check history.' if conflict else 'Review withdrawn. History retained.')
actions=dict(zip(['review','export','history'],[a.trigger for a in toolbar.actions()]))
actions['undo']=undo
def guarded(action):
    try:action()
    except (OSError,sqlite3.Error,ValueError) as exc:
        window.statusBar().showMessage('Operation failed. Check disk space and write access, then retry. '+type(exc).__name__)
actions={key:(lambda fn=fn:guarded(fn)) for key,fn in actions.items()}
window.show()
sys.exit(app.exec())




