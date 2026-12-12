"""Check invalid alt/az inputs do not produce screen coordinates."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os
import re
import signal
import subprocess
import sys
import tempfile

with tempfile.TemporaryDirectory(prefix='stellarium-screen-coordinate-') as directory:
    root = Path(directory)
    (root / 'config.ini').write_text((SOURCE_DIR / 'data/default_cfg.ini').read_text())
    script = root / 'test.ssc'
    script.write_text(r'''function check(condition, name) {
    core.debug((condition ? "PASS: " : "FAIL: ") + name);
}
var valid = core.getScreenXYFromAltAzi("20d", "30d");
check(typeof valid.x === "number" && typeof valid.y === "number", "valid coordinates return screen position");
var malformed = core.getScreenXYFromAltAzi("invalid", "30d");
check(malformed.x === undefined && malformed.y === undefined, "malformed altitude returns no position");
var outside = core.getScreenXYFromAltAzi("100d", "30d");
check(outside.x === undefined && outside.y === undefined, "out-of-range altitude returns no position");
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
    for line in output.splitlines():
        if 'script:' in line and any(tag in line for tag in ('PASS:', 'FAIL:', 'REGRESSION_DONE')):
            print(line.rstrip())
    expected = {'valid coordinates return screen position', 'malformed altitude returns no position',
                'out-of-range altitude returns no position'}
    passes = re.findall(r'script:\s+"PASS: ([^"]+)"', output)
    ok = process.returncode == 0 and expected.issubset(passes) and 'REGRESSION_DONE' in output
    sys.exit(0 if ok else 1)
