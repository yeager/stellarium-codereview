"""Check that one edit to a saved location enables saving its new copy."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os, re, signal, subprocess, sys, tempfile, threading, time

if os.environ.get('STELLARIUM_PRIVATE_XVFB') != '1':
    result = subprocess.run(['xvfb-run', '-a', '/usr/bin/python3', __file__],
                            env=dict(os.environ, STELLARIUM_PRIVATE_XVFB='1'))
    sys.exit(result.returncode)

from Xlib import X, display
from Xlib.ext import xtest

def click(d, x, y):
    xtest.fake_input(d, X.MotionNotify, x=x, y=y)
    xtest.fake_input(d, X.ButtonPress, 1)
    xtest.fake_input(d, X.ButtonRelease, 1)
    d.sync()
    time.sleep(.2)

with tempfile.TemporaryDirectory(prefix='stellarium-location-edit-') as directory:
    root = Path(directory)
    cfg = (SOURCE_DIR / 'data/default_cfg.ini').read_text()
    cfg = re.sub(r'(?m)^app_locale\s*=.*$', 'app_locale=en', cfg)
    cfg = re.sub(r'(?m)^location\s*=.*$', 'location=Paris, Western Europe', cfg)
    (root / 'config.ini').write_text(cfg)
    (root / 'data').mkdir()
    user_file = root / 'data/user_locations.txt'
    user_file.write_text('')
    script = root / 'test.ssc'
    script.write_text('core.setStelProperty("actionShow_Location_Window_Global",true);'
                      'core.wait(0.5);core.debug("READY_FOR_INPUT");core.wait(5.0);'
                      'core.debug("REGRESSION_DONE");core.quitStellarium();')
    env = dict(os.environ, STELLARIUM_DATA_ROOT=str(SOURCE_DIR), QT_QPA_PLATFORM='xcb',
               QTWEBENGINE_DISABLE_SANDBOX='1', LIBGL_ALWAYS_SOFTWARE='1',
               QT_LOGGING_RULES='stel.Scripting.debug=true')
    process = subprocess.Popen([str(BUILD_DIR / 'src/stellarium'), '--user-dir', directory,
                                '--startup-script', str(script), '--full-screen', 'no',
                                '--low-graphics'], cwd=SOURCE_DIR, env=env,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                               text=True, start_new_session=True)
    lines = []
    injected = []

    def read_output():
        for line in process.stdout:
            lines.append(line)
            if 'script:  "READY_FOR_INPUT' in line and not injected:
                injected.append(True)
                time.sleep(1)
                d = display.Display()
                click(d, 432, 486)  # Increment Paris's elevation.
                time.sleep(1)
                click(d, 541, 627)  # Save the edited location.
                d.close()

    reader = threading.Thread(target=read_output, daemon=True)
    reader.start()
    try:
        process.wait(timeout=45)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        process.wait()
    reader.join(timeout=3)
    output = ''.join(lines)
    record = user_file.read_text()
    ok = (process.returncode == 0 and bool(injected)
          and 'script:  "REGRESSION_DONE' in output
          and len(record.splitlines()) == 1 and '\t' in record)
    print('PASS: edited location saved after one change' if ok else 'FAIL: edited location save')
    sys.exit(0 if ok else 1)
