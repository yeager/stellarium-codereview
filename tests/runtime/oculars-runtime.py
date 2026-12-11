from support import SOURCE_DIR, BUILD_DIR
import os, subprocess, tempfile
from pathlib import Path
repo=SOURCE_DIR
exe=str(BUILD_DIR/'src/stellarium')
cases={
 'ocular-idempotent-toggle': ('ccd_count=17', '''Oculars.setFlagRequireSelection(false); core.setStelProperty("StelSkyDrawer.relativeStarScale",2.3); core.setStelProperty("MilkyWay.saturation",0.6); Oculars.enableOcular = true; Oculars.enableOcular = true; Oculars.enableOcular = false; check(Math.abs(core.getStelProperty("StelSkyDrawer.relativeStarScale")-2.3)<0.0001,"repeated eyepiece enable restores original star scale"); check(Math.abs(core.getStelProperty("MilkyWay.saturation")-0.6)<0.0001,"repeated eyepiece enable restores Milky Way saturation"); core.setStelProperty("StelSkyDrawer.relativeStarScale",2.7); Oculars.enableOcular = false; check(Math.abs(core.getStelProperty("StelSkyDrawer.relativeStarScale")-2.7)<0.0001,"inactive eyepiece disable preserves star scale");'''),
 'ccd-idempotent-toggle': ('ccd_count=17', '''core.setStelProperty("StelSkyDrawer.relativeStarScale",2.3); Oculars.toggleCCD(true); Oculars.toggleCCD(true); Oculars.toggleCCD(false); check(Math.abs(core.getStelProperty("StelSkyDrawer.relativeStarScale")-2.3)<0.0001,"repeated CCD enable restores original star scale"); core.setStelProperty("StelSkyDrawer.relativeStarScale",2.3); Oculars.toggleCCD(false); check(Math.abs(core.getStelProperty("StelSkyDrawer.relativeStarScale")-2.3)<0.0001,"inactive CCD disable preserves star scale");'''),
 'multi-turn-rotation': ('ccd_count=17', '''Oculars.selectCCDAtIndex(0); Oculars.setSelectedCCDRotationAngle(0); Oculars.rotateCCD(1085); check(Math.abs(Oculars.getSelectedCCDRotationAngle()-5)<0.0001,"positive multi-turn camera rotation"); Oculars.setSelectedCCDRotationAngle(0); Oculars.rotateCCD(-1085); check(Math.abs(Oculars.getSelectedCCDRotationAngle()+5)<0.0001,"negative multi-turn camera rotation"); Oculars.setSelectedCCDPrismPositionAngle(0); Oculars.rotatePrism(1085); check(Math.abs(Oculars.getSelectedCCDPrismPositionAngle()-5)<0.0001,"multi-turn prism rotation");'''),
 'normal-instruments': ('ccd_count=17', '''Oculars.selectCCDAtIndex(0); Oculars.decrementCCDIndex(); check(Oculars.getSelectedCCDIndex() === 16, "CCD wrap back"); Oculars.incrementCCDIndex(); check(Oculars.getSelectedCCDIndex() === 0, "CCD wrap forward"); Oculars.selectTelescopeAtIndex(0); Oculars.decrementTelescopeIndex(); check(Oculars.getSelectedTelescopeIndex() === 21, "telescope wrap back"); Oculars.incrementTelescopeIndex(); check(Oculars.getSelectedTelescopeIndex() === 0, "telescope wrap forward"); Oculars.selectOcularAtIndex(0); Oculars.decrementOcularIndex(); check(Oculars.getSelectedOcularIndex() === 17, "eyepiece wrap back"); Oculars.incrementOcularIndex(); check(Oculars.getSelectedOcularIndex() === 0, "eyepiece wrap forward"); var angle=Oculars.getSelectedCCDRotationAngle(); Oculars.rotateCCD(5); check(Math.abs(Oculars.getSelectedCCDRotationAngle()-angle-5) < 0.0001, "camera rotation");'''),
 'empty-ccd-navigation': ('ccd_count=0', '''Oculars.decrementCCDIndex(); check(Oculars.getSelectedCCDIndex() === -1, "empty CCD decrement"); Oculars.incrementCCDIndex(); check(Oculars.getSelectedCCDIndex() === -1, "empty CCD increment");'''),
 'missing-telescope-selection': ('telescope_count=0', '''Oculars.selectOcularAtIndex(9); Oculars.selectOcularAtIndex(0); check(Oculars.getSelectedOcularIndex() === 9, "reject eyepiece without telescope"); Oculars.selectOcularAtIndex(17); Oculars.incrementOcularIndex(); check(Oculars.getSelectedOcularIndex() === 17, "reject wrapped eyepiece"); check(Oculars.getSelectedTelescopeIndex() === -1, "keep telescope unselected");'''),
 'empty-ccd-rotation': ('ccd_count=0', '''Oculars.rotateCCD(5); Oculars.rotatePrism(-5); check(Oculars.getSelectedCCDIndex() === -1, "rotation without CCD");'''),
}
import sys
for name in sys.argv[1:] or cases:
 setting,code=cases[name]
 with tempfile.TemporaryDirectory(prefix='stellarium-test-') as d:
  root=Path(d); (root/'modules/Oculars').mkdir(parents=True)
  ini=(repo/'plugins/Oculars/resources/default_ocular.ini').read_text()
  import re
  ini=re.sub(setting.split('=')[0]+r'=\d+',setting,ini)
  (root/'modules/Oculars/ocular.ini').write_text(ini)
  cfg=(repo/'data/default_cfg.ini').read_text()
  cfg=re.sub(r'(?m)^(Satellites|SolarSystemEditor|Exoplanets|MeteorShowers|Novae|FOV)(\s*)= true',r'\1\2= false',cfg)
  (root/'config.ini').write_text(cfg)
  script=root/'check.ssc'; script.write_text('var failed=false; function check(ok,msg) {core.debug((ok ? "PASS: " : "FAIL: ")+msg); if(!ok) failed=true;}\n'+code+'\ncore.debug("REGRESSION_DONE"); core.quitStellarium();')
  env=dict(os.environ, STELLARIUM_DATA_ROOT=str(repo), LIBGL_ALWAYS_SOFTWARE='1', QTWEBENGINE_DISABLE_SANDBOX='1', QT_QPA_PLATFORM='xcb', QT_LOGGING_RULES='stel.Scripting.debug=true')
  try:
   proc=subprocess.run(['xvfb-run','-a']+(['gdb','-batch','-ex','run','-ex','thread apply all bt','--args'] if os.getenv('TEST_GDB') else [])+[exe,'--user-dir',d,'--startup-script',str(script),'--full-screen','no','--low-graphics'],cwd=repo,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=60)
   output=proc.stdout
   (Path(__file__).parent/(name+'.log')).write_text(output)
   lines=[l for l in output.splitlines() if 'script:' in l or 'ASSERT' in l]
   print(name, 'exit='+str(proc.returncode), '\n'+'\n'.join(lines))
   if proc.returncode or re.search(r'script:\s+"FAIL:',output) or not re.search(r'script:\s+"REGRESSION_DONE',output): sys.exit(1)
  except subprocess.TimeoutExpired as e:
   (Path(__file__).parent/(name+'.log')).write_bytes(e.stdout or b'');print(name,'TIMEOUT');sys.exit(1)
