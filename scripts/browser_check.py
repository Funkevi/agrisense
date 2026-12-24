"""Check saved HTML without the desktop bridge in a private Qt browser."""
import os,sys,json
from pathlib import Path
root=Path.cwd().resolve()
assert root==Path(r'D:\Chatgpt projects\AgriVision-AI') and Path(os.environ['TEMP']).resolve()==root/'.local/temp'
os.environ['QTWEBENGINE_CHROMIUM_FLAGS']='--disable-gpu --disable-background-networking --disable-component-update --disable-breakpad'
from PySide6.QtCore import QTimer,QUrl
from PySide6.QtWidgets import QApplication
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebEngineCore import QWebEngineProfile,QWebEnginePage
app=QApplication([])
view=QWebEngineView()
profile=QWebEngineProfile(view)
profile.setPersistentStoragePath(str(root/'runtime'))
profile.setCachePath(str(root/'.local/cache'))
page=QWebEnginePage(profile,view)
view.setPage(page)
view.resize(760,820)
view.setZoomFactor(2)
path=max((root/'runs').glob('*/index.html'),key=lambda p:p.stat().st_mtime)
assert path.resolve()==path
def finish(value):
    print(value,flush=True)
    app.exit(0 if value and all(json.loads(value)) else 3)
def reload_test():
    page.runJavaScript("""(()=>{
    const saved=themeBox.value==='Dark';
    Storage.prototype.setItem=function(){throw Error('storage unavailable')};
    themeBox.value='Light';themeBox.onchange();
    return JSON.stringify([saved,!native,temporary,document.documentElement.dataset.scheme==='Light',document.documentElement.scrollWidth<=innerWidth,count.textContent==='14 annotations',desktop.hidden])
    })()""",finish)
def first():
    page.runJavaScript("themeBox.value='Dark';themeBox.onchange()",lambda *_:view.reload())
    QTimer.singleShot(2400,reload_test)
view.load(QUrl.fromLocalFile(str(path)))
view.show()
QTimer.singleShot(2500,first)
QTimer.singleShot(12000,lambda:app.exit(4))
sys.exit(app.exec())
