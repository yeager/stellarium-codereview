"""Check invalid string sky-image coordinates stop before image loading."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os
import signal
import subprocess
import sys
import tempfile

with tempfile.TemporaryDirectory(prefix='stellarium-sky-image-coordinate-') as directory:
    root = Path(directory)
    (root / 'config.ini').write_text((SOURCE_DIR / 'data/default_cfg.ini').read_text())
    script = root / 'test.ssc'
    script.write_text(r'''core.loadSkyImage("bad-corners", "missing-sky-image.png",
    "invalid", "0d", "1d", "1d", "2d", "2d", "3d", "3d");
core.loadSkyImage("bad-center", "missing-sky-image.png", "invalid", "0d", 10, 0);
core.debug("REGRESSION_DONE");
core.quitStellarium();''')
    env = dict(os.environ, STELLARIUM_DATA_ROOT=str(SOURCE_DIR), QT_QPA_PLATFORM='xcb',
               QTWEBENGINE_DISABLE_SANDBOX='1', LIBGL_ALWAYS_SOFTWARE='1',
               QT_LOGGING_RULES='stel.Scripting.debug=true')
    command = ['xvfb-run', '-a', str(BUILD_DIR / 'src/stellarium'), '--user-dir', directory,
               '--startup-script', str(script), '--full-screen', 'no', '--low-graphics']
    process = subprocess.Popen(command, cwd=SOURCE_DIR, env=env, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, text=True, start_new_session=True)
    try:
        output = process.communicate(timeout=50)[0]
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        output = process.communicate()[0] + '\nTIMEOUT\n'
    invalid_warnings = output.count('Ignoring sky image with invalid string coordinates:')
    requested_missing_file = 'Could not find image "missing-sky-image.png"' in output
    ok = process.returncode == 0 and invalid_warnings == 2 and not requested_missing_file
    print('invalid string sky-image coordinates', 'PASS' if ok else 'FAIL')
    if not ok:
        print(output)
    sys.exit(0 if ok else 1)
