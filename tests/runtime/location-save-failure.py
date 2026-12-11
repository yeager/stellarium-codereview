"""Exercise a failed location save in the real Location dialog under Xvfb."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os, re, signal, subprocess, sys, tempfile, threading, time

if os.environ.get('STELLARIUM_PRIVATE_XVFB') != '1':
    result = subprocess.run(['xvfb-run', '-a', '/usr/bin/python3', __file__],
                            env=dict(os.environ, STELLARIUM_PRIVATE_XVFB='1'))
    sys.exit(result.returncode)

from Xlib import X, XK, display
from Xlib.ext import xtest

def click(d, x, y):
    xtest.fake_input(d, X.MotionNotify, x=x, y=y)
    xtest.fake_input(d, X.ButtonPress, 1)
    xtest.fake_input(d, X.ButtonRelease, 1)
    d.sync()
    time.sleep(.2)

def key(d, name):
    code = d.keysym_to_keycode(XK.string_to_keysym(name))
    xtest.fake_input(d, X.KeyPress, code)
    xtest.fake_input(d, X.KeyRelease, code)

with tempfile.TemporaryDirectory(prefix='stellarium-location-save-') as directory:
    root = Path(directory)
    cfg = (SOURCE_DIR / 'data/default_cfg.ini').read_text()
    cfg = re.sub(r'(?m)^app_locale\s*=.*$', 'app_locale=en', cfg)
    (root / 'config.ini').write_text(cfg)
    (root / 'data').mkdir()
    (root / 'data/user_locations.txt').mkdir()  # A directory cannot be appended to as a file.
    script = root / 'test.ssc'
    script.write_text('core.setStelProperty("actionShow_Location_Window_Global",true);'
                      'core.wait(0.5);core.debug("READY_FOR_INPUT");core.wait(7.0);'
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
                click(d, 152, 553)  # Stop network location updates.
                click(d, 690, 434)  # Name/City field.
                ctrl = d.keysym_to_keycode(XK.string_to_keysym('Control_L'))
                xtest.fake_input(d, X.KeyPress, ctrl)
                key(d, 'a')
                xtest.fake_input(d, X.KeyRelease, ctrl)
                for character in 'failedsave':
                    key(d, character)
                d.sync()
                time.sleep(2)
                click(d, 541, 627)  # Add to list.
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
    ok = (process.returncode == 0 and bool(injected)
          and 'ERROR: Could not open location data file:' in output
          and 'script:  "REGRESSION_DONE' in output
          and (root / 'data/user_locations.txt').is_dir())
    print('PASS: save failure reached in Location dialog' if ok else 'FAIL: save failure fixture')
    sys.exit(0 if ok else 1)
