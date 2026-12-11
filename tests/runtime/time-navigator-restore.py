"""Exercise Time Navigator's Restore defaults button in a private Xvfb."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import os,re,signal,subprocess,sys,tempfile,threading,time

if os.environ.get('STELLARIUM_PRIVATE_XVFB')!='1':
    result=subprocess.run(['xvfb-run','-a',sys.executable,str(Path(__file__).resolve())],env=dict(os.environ,STELLARIUM_PRIVATE_XVFB='1'))
    sys.exit(result.returncode)
from Xlib import X,XK,display
from Xlib.ext import xtest

with tempfile.TemporaryDirectory(prefix='stellarium-time-navigator-') as directory:
    root=Path(directory)
    config=(SOURCE_DIR/'data/default_cfg.ini').read_text()
    config=re.sub(r'(?s)\[plugins_load_at_startup\].*?(?=\n\[)','[plugins_load_at_startup]\nTimeNavigator=true\n',config)
    config=re.sub(r'(?m)^app_locale\s*=.*$','app_locale=en',config)
    config+='\n[TimeNavigator]\nflag_show_button=false\nflag_select_object=false\nflag_center_view=true\n'
    (root/'config.ini').write_text(config)
    script=root/'test.ssc'
    script.write_text('''core.setStelProperty("actionShow_TimeNavigator_dialog",true);core.wait(0.5);
core.debug("READY_FOR_INPUT");core.wait(4.0);
core.debug("FLAGS "+core.getStelProperty("TimeNavigator.flagShowButton")+","+core.getStelProperty("TimeNavigator.flagSelectObject")+","+core.getStelProperty("TimeNavigator.flagCenterView"));
core.debug("REGRESSION_DONE");core.quitStellarium();''')
    env=dict(os.environ,STELLARIUM_DATA_ROOT=str(SOURCE_DIR),QT_QPA_PLATFORM='xcb',QTWEBENGINE_DISABLE_SANDBOX='1',LIBGL_ALWAYS_SOFTWARE='1',QT_LOGGING_RULES='stel.Scripting.debug=true')
    command=[str(BUILD_DIR/'src/stellarium'),'--user-dir',directory,'--startup-script',str(script),'--full-screen','no','--low-graphics']
    process=subprocess.Popen(command,cwd=SOURCE_DIR,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,start_new_session=True)
    lines=[];errors=[];injected=[]
    def inject():
        c=display.Display()
        def click(x,y):
            xtest.fake_input(c,X.MotionNotify,x=x,y=y);xtest.fake_input(c,X.ButtonPress,1);xtest.fake_input(c,X.ButtonRelease,1);c.sync();time.sleep(0.25)
        click(650,78) # Settings tab
        click(329,735) # Restore defaults
        time.sleep(0.25)
        for name in ('Left','Return'): # Confirmation defaults to No
            key=c.keysym_to_keycode(XK.string_to_keysym(name));xtest.fake_input(c,X.KeyPress,key);xtest.fake_input(c,X.KeyRelease,key)
        c.sync();time.sleep(0.35)
        click(278,117) # Show button: default true -> false
        click(278,141) # Select object: default true -> false
        c.close()
    def read_output():
        try:
            for line in process.stdout:
                lines.append(line)
                if 'script:  "READY_FOR_INPUT' in line and not injected:
                    injected.append(True);inject()
        except Exception as error:errors.append(str(error))
    reader=threading.Thread(target=read_output,daemon=True);reader.start()
    try:process.wait(timeout=45)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid,signal.SIGKILL);process.wait();errors.append('application timeout')
    reader.join(timeout=5)
    output=''.join(lines)
    for line in lines:
        if 'script:' in line and ('FLAGS ' in line or 'REGRESSION_DONE' in line):print(line.rstrip())
    ok=process.returncode==0 and injected and not errors and 'restore defaults...' in output and 'script:  "FLAGS false,false,false"' in output and 'script:  "REGRESSION_DONE"' in output
    if errors:print('Input errors:',errors)
    print('PASS: restored controls follow defaults' if ok else 'FAIL: restored controls do not follow defaults')
    sys.exit(0 if ok else 1)
