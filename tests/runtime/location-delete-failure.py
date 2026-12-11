"""Check that a failed user-location rewrite keeps the location in the GUI list."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os, re, signal, subprocess, sys, tempfile, threading, time

if os.environ.get('STELLARIUM_PRIVATE_XVFB') != '1':
    result = subprocess.run(['xvfb-run', '-a', '/usr/bin/python3', __file__, *sys.argv[1:]],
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

def key(d, character):
    code = d.keysym_to_keycode(XK.string_to_keysym(character))
    xtest.fake_input(d, X.KeyPress, code)
    xtest.fake_input(d, X.KeyRelease, code)

with tempfile.TemporaryDirectory(prefix='stellarium-location-delete-') as directory:
    root = Path(directory)
    cfg = (SOURCE_DIR / 'data/default_cfg.ini').read_text()
    cfg = re.sub(r'(?m)^app_locale\s*=.*$', 'app_locale=en', cfg)
    cfg = re.sub(r'(?m)^location\s*=.*$', 'location=DeleteFixture, Northern Europe', cfg)
    cfg += '\n[scripts]\nflag_allow_screenshots_dir=true\n'
    (root / 'config.ini').write_text(cfg)
    data = root / 'data'
    data.mkdir()
    user_file = data / 'user_locations.txt'
    record = 'DeleteFixture\t\tNorthern Europe\tX\t0\t55.000000N\t13.000000E\t0\t0\tEurope/Stockholm\tEarth\t\n'
    user_file.write_text(record)
    writable = '--writable' in sys.argv
    user_file.chmod(0o644 if writable else 0o444)
    data.chmod(0o755 if writable else 0o555)
    script = root / 'test.ssc'
    script.write_text('core.setStelProperty("actionShow_Location_Window_Global",true);'
                      'core.wait(0.5);core.debug("READY_FOR_INPUT");core.wait(5.0);'
                      f'core.screenshot("delete-result",false,"{directory}",true);'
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
                click(d, 643, 627)  # Delete from list.
                click(d, 710, 331)  # Search field.
                for character in 'DeleteFixture':
                    key(d, character)
                d.sync()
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
    image = root / 'delete-result.png'
    if image.exists():
        crop = root / 'list-row.png'
        subprocess.run(['convert', str(image), '-crop', '300x50+605+125', '+repage',
                        '-resize', '400%', '-colorspace', 'Gray', '-negate', str(crop)], check=True)
        ocr = subprocess.run(['tesseract', str(crop), 'stdout'], capture_output=True,
                             text=True, check=True).stdout
    else:
        ocr = ''
    common = process.returncode == 0 and bool(injected) and 'script:  "REGRESSION_DONE' in output
    if writable:
        ok = (common and user_file.read_text() == '' and 'DeleteFixture, Northern Europe' not in ocr)
        label = 'successful deletion removes list entry and file record'
    else:
        ok = (common and user_file.read_text() == record
              and 'ERROR: Could not open location data file:' in output
              and 'DeleteFixture, Northern Europe' in ocr)
        label = 'failed deletion preserves list and file'
    print(('PASS: ' if ok else 'FAIL: ') + label)
    sys.exit(0 if ok else 1)
