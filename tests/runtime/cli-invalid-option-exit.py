"""Check invalid CLI option values return a failure status."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os
import subprocess
import sys
import tempfile

work_tmp = Path(os.environ.get('TMPDIR', BUILD_DIR / '.build-tmp')).resolve()
work_tmp.mkdir(parents=True, exist_ok=True)
os.environ['TMPDIR'] = str(work_tmp)
with tempfile.TemporaryDirectory(prefix='stellarium-invalid-cli-option-', dir=work_tmp) as directory:
    env = dict(os.environ, STELLARIUM_DATA_ROOT=str(SOURCE_DIR), QT_QPA_PLATFORM='xcb',
               QTWEBENGINE_DISABLE_SANDBOX='1', LIBGL_ALWAYS_SOFTWARE='1')
    command = ['xvfb-run', '-a', str(BUILD_DIR / 'src/stellarium'), '--user-dir', directory,
               '--full-screen', 'maybe', '--low-graphics']
    result = subprocess.run(command, cwd=SOURCE_DIR, env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, timeout=30)
passed = result.returncode != 0 and 'ERROR while checking command line options:' in result.stdout
print('invalid-full-screen-value', 'PASS' if passed else 'FAIL')
if not passed:
    print('exit status:', result.returncode)
    print(result.stdout)
sys.exit(not passed)
