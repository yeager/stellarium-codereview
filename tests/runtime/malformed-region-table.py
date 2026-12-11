"""Check startup with a malformed line in a user region-table override."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os,re,signal,subprocess,sys,tempfile
with tempfile.TemporaryDirectory(prefix='stellarium-region-table-') as directory:
    root=Path(directory)
    (root/'config.ini').write_text((SOURCE_DIR/'data/default_cfg.ini').read_text())
    (root/'data').mkdir()
    (root/'data/regions-geoscheme.tab').write_text('malformed-record\n')
    script=root/'test.ssc';script.write_text('core.debug("STARTED_AFTER_REGION_TABLE");core.quitStellarium();')
    env=dict(os.environ,STELLARIUM_DATA_ROOT=str(SOURCE_DIR),QT_QPA_PLATFORM='xcb',QTWEBENGINE_DISABLE_SANDBOX='1',LIBGL_ALWAYS_SOFTWARE='1',QT_LOGGING_RULES='stel.Scripting.debug=true')
    command=['xvfb-run','-a',str(BUILD_DIR/'src/stellarium'),'--user-dir',directory,'--startup-script',str(script),'--low-graphics']
    try:
        result=subprocess.run(command,cwd=SOURCE_DIR,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=35)
        output=result.stdout
        ok=result.returncode==0 and bool(re.search(r'script:\s+"STARTED_AFTER_REGION_TABLE"',output))
        print('exit='+str(result.returncode))
        for line in output.splitlines():
            if 'script:' in line and 'STARTED_AFTER_REGION_TABLE' in line:print(line.rstrip())
    except subprocess.TimeoutExpired:
        ok=False;print('application timeout')
    print('PASS: malformed region record skipped' if ok else 'FAIL: malformed region record')
    sys.exit(0 if ok else 1)
