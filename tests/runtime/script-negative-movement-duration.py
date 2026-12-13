"""Check negative script movement durations do not move away from the target."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os
import re
import signal
import subprocess
import sys
import tempfile

work_tmp = Path(os.environ.get('TMPDIR', BUILD_DIR / '.build-tmp')).resolve()
work_tmp.mkdir(parents=True, exist_ok=True)
os.environ['TMPDIR'] = str(work_tmp)
script_text = '''
core.setTimeRate(0);
core.moveToRaDec("12h", "30d", -1);
core.wait(0.5);
core.debug("VIEW ra=" + core.getViewRaAngle() + " dec=" + core.getViewDecAngle());
core.debug("REGRESSION_DONE");
core.quitStellarium();
'''
with tempfile.TemporaryDirectory(prefix='stellarium-negative-move-duration-', dir=work_tmp) as directory:
    root = Path(directory)
    script = root / 'negative-duration.ssc'
    script.write_text(script_text)
    env = dict(os.environ, STELLARIUM_DATA_ROOT=str(SOURCE_DIR), QT_QPA_PLATFORM='xcb',
               QTWEBENGINE_DISABLE_SANDBOX='1', LIBGL_ALWAYS_SOFTWARE='1',
               QT_LOGGING_RULES='stel.Scripting.debug=true')
    command = ['xvfb-run', '-a', str(BUILD_DIR / 'src/stellarium'), '--user-dir', directory,
               '--startup-script', str(script), '--full-screen', 'no', '--low-graphics']
    process = subprocess.Popen(command, cwd=SOURCE_DIR, env=env, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, text=True, start_new_session=True)
    try:
        output = process.communicate(timeout=45)[0]
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        output = process.communicate()[0] + '\nTIMEOUT\n'
match = re.search(r'VIEW ra=([-+0-9.eE]+) dec=([-+0-9.eE]+)', output)
passed = (process.returncode == 0 and match is not None and
          abs(float(match.group(1)) - 180.0) < 0.01 and
          abs(float(match.group(2)) - 30.0) < 0.01 and
          'REGRESSION_DONE' in output)
print('negative-movement-duration', 'PASS' if passed else 'FAIL')
if not passed:
    print(output)
sys.exit(not passed)
