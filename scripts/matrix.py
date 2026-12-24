"""Interface matrix for the newest saved AgriSense page in an isolated browser profile."""
import json, os, shutil, subprocess, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def run_matrix(url, ready, steps, **extra):
    profile = ROOT / '.local/temp' / ('m' + uuid.uuid4().hex[:8])
    profile.mkdir(parents=True)
    config = profile / 'config.json'
    env = os.environ.copy()
    # Chrome refuses remote debugging unless the user folder contains AppData/Local.
    folders = dict(USERPROFILE='u', LOCALAPPDATA='u/AppData/Local', APPDATA='u/AppData/Roaming', TEMP='t', TMP='t')
    for key, name in folders.items():
        (profile / name).mkdir(parents=True, exist_ok=True)
        env[key] = str(profile / name)
    config.write_text(json.dumps(dict(url=url, ready=ready, steps=steps, profile=str(profile / 'c'), **extra)), encoding='utf8')
    try:
        return subprocess.run([r'D:\nodejs\node.exe', str(Path(__file__).with_name('matrix.mjs')), str(config)], cwd=ROOT, env=env, timeout=150).returncode
    finally:
        shutil.rmtree(profile, ignore_errors=True)

steps = [
    dict(do="next.focus();window.was=title.textContent", keys=['Enter'], expect="title.textContent!==was", label='Enter moves to the next patch'),
    dict(do="document.querySelector('summary').focus()", keys=['Enter'], expect="document.querySelector('details').open", label='Enter opens Help'),
    dict(keys=['Escape'], expect="!document.querySelector('details[open]')", label='Escape closes Help'),
    dict(do="buttons[2].click();themeBox.value='Dark';themeBox.dispatchEvent(new Event('change'))", expect="mode===2&&select.selectedIndex===1&&document.documentElement.dataset.scheme==='Dark'", label='theme change keeps patch and tab'),
]
run = max((ROOT / 'runs').glob('*/index.html'), key=lambda p: p.stat().st_mtime)
saved = run.read_text(encoding='utf8')
# The desktop puts the saved run into the current page, so the check does the same.
before, after = (ROOT / 'web/index.html').read_text(encoding='utf8').split('/*SAMPLES*/[]')
page = ROOT / '.local/temp' / ('page-' + uuid.uuid4().hex + '.html')
page.write_text(before.replace('<meta', '<base href="' + run.parent.as_uri() + '/"><meta', 1) + saved.split('const data=', 1)[1].split(', select=document.', 1)[0] + after, encoding='utf8')
import atexit; atexit.register(page.unlink)
sys.exit(run_matrix(page.as_uri(), "typeof data!=='undefined'&&document.getElementById('count').textContent.includes('annotations')", steps))
