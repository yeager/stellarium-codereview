"""Check invalid CLI coordinates do not replace configured location values."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os
import re
import signal
import subprocess
import sys
import tempfile

cases = {
    'invalid-latitude': ('--latitude', 'invalid'),
    'out-of-range-latitude': ('--latitude', '100d'),
    'invalid-longitude': ('--longitude', 'invalid'),
    'out-of-range-longitude': ('--longitude', '250d', '--latitude', '30d'),
}
failures = 0
for name, arguments in cases.items():
    with tempfile.TemporaryDirectory(prefix='stellarium-cli-invalid-coordinate-') as directory:
        root = Path(directory)
        config = (SOURCE_DIR / 'data/default_cfg.ini').read_text()
        config += '\n[location_run_once]\nlatitude=0.5235987755982988\nlongitude=1.0471975511965976\n'
        (root / 'config.ini').write_text(config)
        script = root / 'test.ssc'
        script.write_text(
            'var x=core.getObserverLocationInfo();'
            'core.debug("LOC lat="+x.latitude+" lon="+x.longitude);'
            'core.debug("REGRESSION_DONE");core.quitStellarium();'
        )
        env = dict(os.environ, STELLARIUM_DATA_ROOT=str(SOURCE_DIR), QT_QPA_PLATFORM='xcb',
                   QTWEBENGINE_DISABLE_SANDBOX='1', LIBGL_ALWAYS_SOFTWARE='1',
                   QT_LOGGING_RULES='stel.Scripting.debug=true')
        command = ['xvfb-run', '-a', str(BUILD_DIR / 'src/stellarium'), '--user-dir', directory,
                   '--startup-script', str(script), '--full-screen', 'no', '--low-graphics', *arguments]
        process = subprocess.Popen(command, cwd=SOURCE_DIR, env=env, stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT, text=True, start_new_session=True)
        try:
            output = process.communicate(timeout=45)[0]
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            output = process.communicate()[0] + '\nTIMEOUT\n'
        match = re.search(r'LOC lat=([-+0-9.eE]+) lon=([-+0-9.eE]+)', output)
        passed = (process.returncode == 0 and match is not None and
                  abs(float(match.group(1)) - 30.0) < 0.0001 and
                  abs(float(match.group(2)) - 60.0) < 0.0001 and
                  'REGRESSION_DONE' in output)
        print(name, 'PASS' if passed else 'FAIL', flush=True)
        if not passed:
            print(output, flush=True)
        failures += not passed
sys.exit(bool(failures))
