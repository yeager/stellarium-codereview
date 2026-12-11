"""Check CLI compass coordinates with and without surrounding whitespace."""
from support import SOURCE_DIR,BUILD_DIR
from pathlib import Path
import os,re,signal,subprocess,sys,tempfile
cases={'signed-whitespace':(' \t-59.5d ',' \t-18.5d ',-59.5,-18.5),'plain':('59N','18E',59,18),'trailing-space':('59N ','18E ',59,18),'mixed-whitespace':(' 59N\t ',' 18E\t ',59,18),'south-west':('59d30mS ','18d30m0sW ',-59.5,-18.5)}
failures=0
for name in sys.argv[1:] or cases:
 latitude,longitude,expected_lat,expected_lon=cases[name]
 with tempfile.TemporaryDirectory(prefix='stellarium-cli-coordinate-') as directory:
  root=Path(directory);config=(SOURCE_DIR/'data/default_cfg.ini').read_text()
  config=re.sub(r'(?s)\[plugins_load_at_startup\].*?(?=\n\[)','[plugins_load_at_startup]\n',config)
  (root/'config.ini').write_text(config)
  script=root/'test.ssc'
  script.write_text('var location=core.getObserverLocationInfo();core.debug("latitude="+location.latitude+" longitude="+location.longitude);core.debug((Math.abs(location.latitude-('+str(expected_lat)+'))<0.0001 && Math.abs(location.longitude-('+str(expected_lon)+'))<0.0001 ? "PASS: " : "FAIL: ")+"CLI compass coordinates");core.debug("REGRESSION_DONE");core.quitStellarium();')
  env=dict(os.environ,STELLARIUM_DATA_ROOT=str(SOURCE_DIR),QT_QPA_PLATFORM='xcb',QTWEBENGINE_DISABLE_SANDBOX='1',LIBGL_ALWAYS_SOFTWARE='1',QT_LOGGING_RULES='stel.Scripting.debug=true')
  command=['xvfb-run','-a',str(BUILD_DIR/'src/stellarium'),'--user-dir',directory,'--startup-script',str(script),'--full-screen','no','--low-graphics','--latitude',latitude,'--longitude',longitude]
  process=subprocess.Popen(command,cwd=SOURCE_DIR,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,start_new_session=True)
  try:output=process.communicate(timeout=45)[0]
  except subprocess.TimeoutExpired:
   os.killpg(process.pid,signal.SIGKILL);output=process.communicate()[0]+'\nTIMEOUT\n'
  (Path(__file__).resolve().parent/('cli-coordinate-'+name+'.log')).write_text(output)
  ok=process.returncode==0 and bool(re.search(r'script:\s+"REGRESSION_DONE',output)) and not re.search(r'script:\s+"FAIL:',output)
  print(name,'PASS' if ok else 'FAIL','exit='+str(process.returncode),flush=True)
  for line in output.splitlines():
   if 'script:' in line and any(word in line for word in ['PASS:','FAIL:','latitude=']):print(line.rstrip(),flush=True)
  failures+=not ok
sys.exit(bool(failures))
