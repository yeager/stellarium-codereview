"""Check which camera receives an edit after reopening the dialog, in a private Xvfb."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import json,os,re,signal,subprocess,sys,tempfile,threading

if os.environ.get('STELLARIUM_PRIVATE_XVFB')!='1':
    result=subprocess.run(['xvfb-run','-a',sys.executable,str(Path(__file__).resolve())],env=dict(os.environ,STELLARIUM_PRIVATE_XVFB='1'))
    sys.exit(result.returncode)

from Xlib import X,XK,display
from Xlib.ext import xtest

# Coordinates are for the fixture's 1024x768 window and default font size.
x=int(os.environ.get('STELLARIUM_ROTATION_X','680'))
y=int(os.environ.get('STELLARIUM_ROTATION_Y','331'))
with tempfile.TemporaryDirectory(prefix='stellarium-mosaic-input-') as directory:
    root=Path(directory)
    config=(SOURCE_DIR/'data/default_cfg.ini').read_text()
    config=re.sub(r'(?s)\[plugins_load_at_startup\].*?(?=\n\[)','[plugins_load_at_startup]\nMosaicCamera=true\n',config)
    config=re.sub(r'(?m)^app_locale\s*=.*$','app_locale=en',config)
    config+='\n[MosaicCamera]\ncurrentCamera=LSSTCam\n'
    (root/'config.ini').write_text(config)
    script=root/'test.ssc'
    script.write_text('''function check(ok,msg){core.debug((ok?"PASS: ":"FAIL: ")+msg);}
core.setObserverLocation(0,0,0,0,"Test Site","Earth");
core.setDate("2000-01-01T12:00:00","utc");
core.setStelProperty("actionShow_MosaicCamera_dialog",true);core.wait(0.1);
core.setStelProperty("actionShow_MosaicCamera_dialog",false);
MosaicCamera.currentCamera="DECam";MosaicCamera.rotation=25;
core.setStelProperty("actionShow_MosaicCamera_dialog",true);core.wait(0.2);
core.debug("READY_FOR_INPUT");core.wait(2.0);
core.debug("DECam rotation="+MosaicCamera.rotation);
check(Math.abs(MosaicCamera.rotation-30)<0.0001,"edit reaches selected DECam");
MosaicCamera.currentCamera="LSSTCam";
core.debug("LSSTCam rotation="+MosaicCamera.rotation);
check(Math.abs(MosaicCamera.rotation)<0.0001,"previous LSSTCam remains unchanged");
core.debug("REGRESSION_DONE");core.quitStellarium();''')
    env=dict(os.environ,STELLARIUM_DATA_ROOT=str(SOURCE_DIR),QT_QPA_PLATFORM='xcb',QTWEBENGINE_DISABLE_SANDBOX='1',LIBGL_ALWAYS_SOFTWARE='1',QT_LOGGING_RULES='stel.Scripting.debug=true')
    command=[str(BUILD_DIR/'src/stellarium'),'--user-dir',directory,'--startup-script',str(script),'--full-screen','no','--low-graphics']
    process=subprocess.Popen(command,cwd=SOURCE_DIR,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,start_new_session=True)
    lines=[];injected=[];errors=[]
    def read_output():
        try:
            for line in process.stdout:
                lines.append(line)
                if re.search(r'script:\s+"READY_FOR_INPUT',line) and not injected:
                    connection=display.Display()
                    xtest.fake_input(connection,X.MotionNotify,x=x,y=y)
                    xtest.fake_input(connection,X.ButtonPress,1)
                    xtest.fake_input(connection,X.ButtonRelease,1)
                    def key(name,event):
                        xtest.fake_input(connection,event,connection.keysym_to_keycode(XK.string_to_keysym(name)))
                    key('Control_L',X.KeyPress);key('a',X.KeyPress);key('a',X.KeyRelease);key('Control_L',X.KeyRelease)
                    for char in '30':key(char,X.KeyPress);key(char,X.KeyRelease)
                    key('Return',X.KeyPress);key('Return',X.KeyRelease)
                    connection.sync();connection.close();injected.append(True)
        except Exception as error:errors.append(str(error))
    reader=threading.Thread(target=read_output,daemon=True);reader.start()
    try:process.wait(timeout=45)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid,signal.SIGKILL);process.wait();errors.append('application timeout')
    reader.join(timeout=5)
    output=''.join(lines)
    (Path(__file__).resolve().parent/'mosaic-dialog-input.log').write_text(output+'\n'.join(errors))
    for line in lines:
        if 'script:' in line and any(word in line for word in ['PASS:','FAIL:','rotation=','REGRESSION_DONE']):print(line.rstrip())
    ok=process.returncode==0 and injected and not errors and re.search(r'script:\s+"REGRESSION_DONE',output) and not re.search(r'script:\s+"FAIL:',output)
    if errors:print('Input errors:',errors)
    print('PASS: dialog input scenario' if ok else 'FAIL: dialog input scenario')
    sys.exit(0 if ok else 1)
