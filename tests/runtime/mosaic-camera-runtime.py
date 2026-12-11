"""Exercise Mosaic Camera startup and settings with temporary user directories."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os, re, signal, subprocess, sys, tempfile, json
repo=SOURCE_DIR
logs=Path(__file__).resolve().parent
empty='require(MosaicCamera.currentCamera === "", "empty camera selection"); MosaicCamera.nextCamera(); MosaicCamera.previousCamera(); MosaicCamera.setViewToCamera(); require(MosaicCamera.currentCamera === "", "empty camera actions preserve selection");'
cases={
 'dialog-reopen':('currentCamera=LSSTCam\n', 'defaults', 'core.setAppLanguage("en"); core.setObserverLocation(0,0,0,0,"Test Site","Earth"); core.setDate("2000-01-01T12:00:00","utc"); core.setStelProperty("actionShow_MosaicCamera_dialog",true); core.wait(0.1); core.setStelProperty("actionShow_MosaicCamera_dialog",false); MosaicCamera.currentCamera="DECam"; MosaicCamera.ra=90; MosaicCamera.dec=12; MosaicCamera.rotation=25; core.setStelProperty("actionShow_MosaicCamera_dialog",true); core.wait(0.2); require(MosaicCamera.currentCamera === "DECam", "module retains camera on reopen");'),
 'dialog-selection':('currentCamera=DECam\n', 'defaults', 'require(MosaicCamera.currentCamera === "DECam", "saved camera selected before dialog"); core.setStelProperty("actionShow_MosaicCamera_dialog",true); core.wait(0.1); require(core.getStelProperty("actionShow_MosaicCamera_dialog") === true, "camera dialog is visible"); require(MosaicCamera.currentCamera === "DECam", "opening dialog preserves selected camera");'),
 'empty-dialog-restore':('', '{"order":[]}', 'core.setStelProperty("actionShow_MosaicCamera_dialog",true); core.wait(0.1); require(core.getStelProperty("actionShow_MosaicCamera_dialog") === true, "empty camera dialog is visible"); MosaicCamera.restoreDefaults(); require(MosaicCamera.currentCamera === "LSSTCam", "restoring defaults selects first camera with dialog open"); require(core.getStelProperty("actionShow_MosaicCamera_dialog") === true, "camera dialog remains visible after restore");'),
 'empty-order':('', '{"order":[]}', empty),
 'missing-order':('', None, empty),
 'invalid-order-json':('', '{', empty),
 'stale-camera':('currentCamera=RemovedCamera\n', 'defaults', 'require(MosaicCamera.currentCamera === "LSSTCam", "stale camera falls back to first camera");'),
 'restore-flags':('enabled=true\nshowButton=false\n', 'defaults', 'require(MosaicCamera.enabled === true && MosaicCamera.showButton === false, "nondefault initial flags"); MosaicCamera.restoreDefaults(); require(MosaicCamera.enabled === false, "restore disables overlay"); require(MosaicCamera.showButton === true, "restore shows toolbar button");'),
}
failed=False
for name in sys.argv[1:] or cases:
 settings,order,code=cases[name]
 with tempfile.TemporaryDirectory(prefix='stellarium-mosaic-') as d:
  directory=Path(d)
  if order!='defaults':
   cameras=directory/'modules/MosaicCamera';cameras.mkdir(parents=True)
   if order is None:(cameras/'keep.txt').write_text('Nonempty directory without an order file.\n')
   else:(cameras/'camera_order.json').write_text(order)
  cfg=(repo/'data/default_cfg.ini').read_text()
  cfg=re.sub(r'(?s)\[plugins_load_at_startup\].*?(?=\n\[)','[plugins_load_at_startup]\nMosaicCamera=true\n',cfg)
  cfg+='\n[MosaicCamera]\n'+settings+'\n[scripts]\nflag_allow_screenshots_dir=true\n'
  (directory/'config.ini').write_text(cfg)
  script=directory/'test.ssc'
  if os.environ.get('STELLARIUM_TEST_SCREENSHOT_DIR'):
   destination=Path(os.environ['STELLARIUM_TEST_SCREENSHOT_DIR']).resolve();destination.mkdir(parents=True,exist_ok=True)
   code+='core.screenshot('+json.dumps('mosaic-'+name)+',false,'+json.dumps(str(destination))+',true);core.wait(0.2);'
  script.write_text('function require(ok,msg){if(!ok) throw new Error(msg);core.debug("PASS: "+msg);} try {'+code+' core.wait(0.1); core.debug("REGRESSION_DONE");} catch(e){core.debug("FAIL: "+e);} core.quitStellarium();')
  env=dict(os.environ,STELLARIUM_DATA_ROOT=str(repo),QT_QPA_PLATFORM='xcb',QTWEBENGINE_DISABLE_SANDBOX='1',LIBGL_ALWAYS_SOFTWARE='1',QT_LOGGING_RULES='stel.Scripting.debug=true')
  command=['xvfb-run','-a']+(['gdb','-batch','-ex','run','-ex','bt','--args'] if os.environ.get('STELLARIUM_TEST_GDB') else [])+[str(BUILD_DIR/'src/stellarium'),'--user-dir',d,'--startup-script',str(script),'--full-screen','no','--low-graphics']
  process=subprocess.Popen(command,cwd=repo,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,start_new_session=True)
  try:output=process.communicate(timeout=45)[0]
  except subprocess.TimeoutExpired:
   os.killpg(process.pid,signal.SIGKILL);output=process.communicate()[0]+'\nTIMEOUT\n'
  (logs/('mosaic-'+name+'.log')).write_text(output)
  ok=process.returncode==0 and bool(re.search(r'script:\s+"REGRESSION_DONE',output)) and not re.search(r'script:\s+"FAIL:',output)
  print(name,'PASS' if ok else 'FAIL','exit='+str(process.returncode),flush=True)
  for line in output.splitlines():
   if re.search(r'script:\s+"(?:FAIL|PASS):',line):print(line,flush=True)
  failed|=not ok
sys.exit(failed)
