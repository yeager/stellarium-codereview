from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import subprocess, tempfile,sys
repo=SOURCE_DIR
s=Path(sys.argv[1]).read_text() if len(sys.argv)>1 else (repo/'plugins/Oculars/src/Oculars.cpp').read_text()
names=['incrementCCDIndex','decrementCCDIndex','incrementTelescopeIndex','decrementTelescopeIndex','incrementOcularIndex','decrementOcularIndex','selectOcularAtIndex','selectTelescopeAtIndex','rotateCCD','rotatePrism']
methods=[]
for name in names:
 start=s.index('void Oculars::'+name+'(');end=s.index('\n}',start)+2
 methods.append(s[start:end].replace('Oculars::',''))
code=r'''
#include <QList>
#include <cassert>
#include <cmath>
#include <cstdio>
#define emit
struct Ocular {bool binocular=false; bool isBinoculars(){return binocular;}};
struct CCD {double angle=0,prism=0;double chipRotAngle(){return angle;} void setChipRotAngle(double v){angle=v;} double prismPosAngle(){return prism;} void setPrismPosAngle(double v){prism=v;}};
struct Oculars {
 int selectedCCDIndex=-1,selectedTelescopeIndex=-1,selectedOcularIndex=-1;
 QList<CCD*> ccds; QList<int> telescopes; QList<Ocular*> oculars;
 void selectedCCDChanged(int){} void selectedTelescopeChanged(int){} void selectedOcularChanged(int){}
 void selectedCCDRotationAngleChanged(double){} void selectedCCDPrismPositionAngleChanged(double){}
 METHODS
};
int main(int argc,char** argv){
 int which=argc>1 ? atoi(argv[1]):0;
 if(which==0){ Oculars o; o.decrementCCDIndex();assert(o.selectedCCDIndex==-1);o.incrementCCDIndex();assert(o.selectedCCDIndex==-1);o.decrementTelescopeIndex();assert(o.selectedTelescopeIndex==-1);o.incrementTelescopeIndex();assert(o.selectedTelescopeIndex==-1);o.incrementOcularIndex();o.decrementOcularIndex();assert(o.selectedOcularIndex==-1); }
 if(which==1){ Oculars o; Ocular binocular{true},eyepiece{false};o.oculars={&eyepiece,&binocular};o.selectedOcularIndex=1;o.selectOcularAtIndex(0);assert(o.selectedOcularIndex==1);o.incrementOcularIndex();assert(o.selectedOcularIndex==1 && o.selectedTelescopeIndex==-1);o.decrementOcularIndex();assert(o.selectedOcularIndex==1 && o.selectedTelescopeIndex==-1);o.telescopes={1};o.incrementOcularIndex();assert(o.selectedOcularIndex==0 && o.selectedTelescopeIndex==0);o.decrementOcularIndex();assert(o.selectedOcularIndex==1); }
 if(which==2){ Oculars o;o.rotateCCD(5);o.rotatePrism(-5); CCD c;o.ccds={&c};o.selectedCCDIndex=0;o.rotateCCD(5);o.rotatePrism(-5);assert(c.angle==5 && c.prism==-5);o.selectedCCDIndex=1;o.rotateCCD(5);o.rotatePrism(5); }
 puts("PASS");
}
'''.replace('METHODS','\n'.join(methods))
flags=subprocess.check_output(['pkg-config','--cflags','--libs','Qt6Core'],text=True).split()
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'test.cpp';p.write_text(code)
 subprocess.run(['g++','-std=c++17','-g',str(p),*flags,'-o',d+'/test'],check=True)
 failed=False
 for case in range(3):
  p=subprocess.run([d+'/test',str(case)],capture_output=True,text=True)
  print('case',case,'exit',p.returncode,p.stdout.strip(),p.stderr.strip());failed|=p.returncode!=0
 sys.exit(int(failed))
