from pathlib import Path
import sys,uuid
source=Path('src/view.py').resolve()
__file__=str(source)
sandbox=Path.cwd()/'.local/temp'/uuid.uuid4().hex
assert sandbox.resolve()==sandbox
(sandbox/'runtime').mkdir(parents=True)
code=source.read_text(encoding='utf8').replace('sys.exit(app.exec())','').replace("dbpath=root/","dbpath=sandbox/").replace("dest=root/","dest=sandbox/")
exec(compile(code,str(source),'exec'))
from PySide6.QtWidgets import QComboBox
from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
stage=0
def tick():
    global stage
    modal=app.activeModalWidget()
    if stage in (0,2):
        page.runJavaScript("document.querySelector('[data-action=review]').click()")
        stage+=1
    elif stage==1 and isinstance(modal,QInputDialog):
        QTest.keyClick(modal,Qt.Key_Escape)
        assert db.execute('select count(*) from revisions').fetchone()[0]==0
        stage=2
    elif stage==3 and isinstance(modal,QInputDialog):
        assert 'Weed' in modal.findChild(QComboBox).currentText()
        stage=4
        modal.accept()
    elif stage==4 and isinstance(modal,QInputDialog):
        modal.findChild(QComboBox).setCurrentText('Weed')
        stage=5
        modal.accept()
    elif stage==5 and not modal:
        assert revision('G0022035_b_0_0',0)==1
        stage=6
        page.runJavaScript("document.querySelector('[data-action=undo]').click()")
    elif stage==6 and isinstance(modal,QMessageBox):
        stage=7
        modal.button(QMessageBox.Yes).click()
    elif stage==7 and not modal:
        stage=8
        page.runJavaScript("document.querySelector('[data-action=export]').click()")
    elif stage==8 and list(sandbox.glob('runtime/*/expert_reviews.csv')):
        with open(next(sandbox.glob('runtime/*/expert_reviews.csv'))) as f:
            assert [r['finding'] for r in csv.DictReader(f)]==['Weed','Withdrawn']
        print('PASS escape, provider confirmation, undo and CSV')
        app.exit(0)
timer=QTimer()
timer.timeout.connect(tick)
QTimer.singleShot(2500,lambda:timer.start(350))
QTimer.singleShot(18000,lambda:(print('timeout',stage),app.exit(5)))
sys.exit(app.exec())
