"""Check invalid scripted movement coordinates leave the view unchanged."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os
import re
import signal
import subprocess
import sys
import tempfile

with tempfile.TemporaryDirectory(prefix='stellarium-script-invalid-coordinate-') as directory:
    root = Path(directory)
    config = (SOURCE_DIR / 'data/default_cfg.ini').read_text()
    (root / 'config.ini').write_text(config)
    script = root / 'test.ssc'
    script.write_text(r'''function checkNoMove(name, move) {
    var ra = core.getViewRaJ2000Angle();
    var dec = core.getViewDecJ2000Angle();
    move();
    core.wait(0.1);
    var afterRa = core.getViewRaJ2000Angle();
    var afterDec = core.getViewDecJ2000Angle();
    var raDelta = Math.abs(((afterRa - ra + 540) % 360) - 180);
    var passed = raDelta < 0.01 && Math.abs(afterDec - dec) < 0.01;
    core.debug((passed ? "PASS: " : "FAIL: ") + name);
}
core.moveToRaDecJ2000("8h", "20d", 0);
core.wait(0.2);
checkNoMove("malformed equatorial coordinates", function() { core.moveToRaDec("invalid", "0d", 0); });
checkNoMove("out-of-range equatorial declination", function() { core.moveToRaDecJ2000("8h", "100d", 0); });
checkNoMove("malformed horizontal coordinates", function() { core.moveToAltAzi("invalid", "0d", 0); });
checkNoMove("out-of-range galactic latitude", function() { core.moveToGalLongLat("0d", "100d", 0); });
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
    script_passes = re.findall(r'script:\s+\"PASS: ([^\"]+)\"', output)
    expected = {'malformed equatorial coordinates', 'out-of-range equatorial declination',
                'malformed horizontal coordinates', 'out-of-range galactic latitude'}
    passed = process.returncode == 0 and expected.issubset(script_passes) and 'REGRESSION_DONE' in output
    sys.exit(0 if passed else 1)
