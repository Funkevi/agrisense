from pathlib import Path
import sys
source=Path('src/view.py').resolve()
__file__=str(source)
exec(compile(source.read_text().replace('sys.exit(app.exec())',''),str(source),'exec'))
expected=sys.argv[1]
target=sys.argv[2]
def done(result):
    print(result,flush=True)
    good=json.loads(result)==[expected,target,'G0022035_b_0_1',2,True] and themefile.read_text()==target
    app.exit(0 if good else 11)
def test():
    page.runJavaScript("""(()=>{let start=themeBox.value;select.selectedIndex=1;buttons[2].click();themeBox.value='%s';themeBox.onchange();return JSON.stringify([start,themeBox.value,select.value,mode,document.documentElement.scrollWidth<=innerWidth])})()"""%target,done)
window.resize(360,780)
QTimer.singleShot(1900,test)
QTimer.singleShot(8000,lambda:app.exit(12))
sys.exit(app.exec())
