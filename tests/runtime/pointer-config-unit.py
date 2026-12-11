"""Compile the production configuration loader with Qt and minimal module stubs."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import subprocess, tempfile, sys
repo=SOURCE_DIR
source=(repo/'plugins/PointerCoordinates/src/PointerCoordinates.cpp').read_text()
start=source.index('void PointerCoordinates::loadConfiguration(')
end=source.index('\n}', start)+2
method=source[start:end].replace('PointerCoordinates::','')
code=r'''
#include <QSettings>
#include <QStringList>
#include <QTemporaryDir>
#include <QDebug>
#include <cassert>
struct Vec3f { Vec3f(){} Vec3f(const QString&){} };
struct PointerCoordinates {
 QSettings* conf; Vec3f textColor;
 bool flagShowCoordinatesButton,flagShowConstellation,flagShowCrossedLines,flagShowElongation;
 int x=-99,y=-99;
 void setFlagEnableAtStartup(bool){} void setFontSize(int){}
 void setCurrentCoordinatesPlaceKey(const QString&){} void setCurrentCoordinateSystemKey(const QString&){}
 void setCustomCoordinatesPlace(int px,int py){x=px;y=py;}
 METHOD
};
int main(int argc,char** argv){
 assert(argc==2);int index=QString(argv[1]).toInt();
 const QList<QVariant> values={QString("10,20"),QStringList{"10","20"},QString("10"),QString(""),QString("x,20"),QString("10,"),QString("10,20,30"),QString("-4,9"),QString("999999999999,20")};
 QTemporaryDir directory;QSettings settings(directory.path()+"/config.ini",QSettings::IniFormat);
 settings.setValue("PointerCoordinates/custom_coordinates",values.at(index));
 PointerCoordinates module;module.conf=&settings;module.loadConfiguration();
 const bool valid=index==0 || index==1 || index==7;
 const int expectedX=index==7 ? -4 : 10;
 const int expectedY=index==7 ? 9 : 20;
 if(module.x!=(valid ? expectedX:1) || module.y!=(valid ? expectedY:1)){
  qCritical()<<"FAIL: case"<<index<<"actual"<<module.x<<module.y;
  return 1;
 }
 qInfo()<<"PASS: case"<<index<<"coordinates"<<module.x<<module.y;
}
'''.replace('METHOD',method)
flags=subprocess.check_output(['pkg-config','--cflags','--libs','Qt6Core'],text=True).split()
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'check.cpp';p.write_text(code)
 subprocess.run(['g++','-std=c++17',str(p),*flags,'-o',d+'/check'],check=True)
 failures=0
 for i in range(9):
  result=subprocess.run([d+'/check',str(i)],capture_output=True,text=True)
  print('case',i,'exit',result.returncode,(result.stdout+result.stderr).strip())
  failures+=bool(result.returncode)
 sys.exit(bool(failures))
