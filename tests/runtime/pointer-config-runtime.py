"""Test Pointer Coordinates configuration and Mosaic Camera startup under Xvfb."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os, re, signal, subprocess, sys, tempfile
root=Path(__file__).resolve().parents[2]
repo=SOURCE_DIR
logs=Path(__file__).resolve().parent
cases={'quoted-pair':'"10,20"','ini-list':'10,20','single-coordinate':'10','empty':'""'}
failed=False
for name in sys.argv[1:] or cases:
 with tempfile.TemporaryDirectory(prefix='stellarium-pointer-') as d:
  directory=Path(d)
  cfg=(repo/'data/default_cfg.ini').read_text()
  cfg=re.sub(r'(?s)\[plugins_load_at_startup\].*?(?=\n\[)','[plugins_load_at_startup]\nPointerCoordinates = true\nMosaicCamera = true\n',cfg)
  cfg+='\n[PointerCoordinates]\ncustom_coordinates='+cases[name]+'\n'
  (directory/'config.ini').write_text(cfg)
  script=directory/'test.ssc'
  script.write_text('function require(ok,msg) { if(!ok) throw new Error(msg); core.debug("PASS: "+msg); } try { require(MosaicCamera.enabled === false,"Mosaic Camera starts disabled"); require(MosaicCamera.showButton === true,"Mosaic Camera toolbar default"); var initial = MosaicCamera.currentCamera; MosaicCamera.nextCamera(); require(MosaicCamera.currentCamera !== initial,"Mosaic Camera next selection"); MosaicCamera.previousCamera(); require(MosaicCamera.currentCamera === initial,"Mosaic Camera previous selection"); PointerCoordinates.enableCoordinates(true); PointerCoordinates.setCurrentCoordinatesPlaceKey("Custom"); core.wait(0.1); core.debug("REGRESSION_DONE"); } catch(e) { core.debug("FAIL: "+e); } core.quitStellarium();')
  env=dict(os.environ,STELLARIUM_DATA_ROOT=str(repo),QT_QPA_PLATFORM='xcb',QTWEBENGINE_DISABLE_SANDBOX='1',LIBGL_ALWAYS_SOFTWARE='1',QT_LOGGING_RULES='stel.Scripting.debug=true')
  command=['xvfb-run','-a',str(BUILD_DIR/'src/stellarium'),'--user-dir',d,'--startup-script',str(script),'--full-screen','no','--low-graphics']
  process=subprocess.Popen(command,cwd=repo,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,start_new_session=True)
  try:
   output=process.communicate(timeout=45)[0]
  except subprocess.TimeoutExpired:
   os.killpg(process.pid,signal.SIGKILL)
   output=process.communicate()[0]+'\nTIMEOUT\n'
  (logs/('pointer-config-'+name+'.log')).write_text(output)
  ok=process.returncode==0 and bool(re.search(r'script:\s+"REGRESSION_DONE',output)) and not re.search(r'script:\s+"FAIL:',output)
  print(name,'PASS' if ok else 'FAIL','exit='+str(process.returncode),flush=True)
  failed|=not ok
sys.exit(failed)
