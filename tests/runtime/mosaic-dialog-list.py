"""Compile the production list-population method with Qt widgets and module stubs."""
from support import SOURCE_DIR
from pathlib import Path
import subprocess,tempfile,os
source=(SOURCE_DIR/'plugins/MosaicCamera/src/gui/MosaicCameraDialog.cpp').read_text()
start=source.index('void MosaicCameraDialog::setCameraNames(')
end=source.index('\n}',start)+2
method=source[start:end]
code=r'''
#include <QApplication>
#include <QListWidget>
#include <QTextBrowser>
#include <QDebug>
struct Module {
 QString current;
 QString getCurrentCamera() const {return current;}
 void setCurrentCamera(const QString& name){current=name;}
};
struct Ui {
 QListWidget* cameraListWidget=new QListWidget;
 QTextBrowser* cameraTextBrowser=new QTextBrowser;
 ~Ui(){delete cameraListWidget;delete cameraTextBrowser;}
};
struct MosaicCameraDialog {
 Ui storage;Ui* ui=&storage;Module* mc;
 QString currentCameraName;
 bool controlsEnabled=false;int refreshes=0;
 void enableUIElements(bool value){controlsEnabled=value;}
 void updateDialogFields(){++refreshes;}
 void setCameraNames(const QStringList&);
};
METHOD
int main(int argc,char** argv){
 QApplication app(argc,argv);int failures=0;
 for(int test=0;test<3;++test){
  Module module;module.current=test==0 ? "DECam" : test==1 ? "RemovedCamera" : "";
  MosaicCameraDialog dialog;dialog.mc=&module;
  const QStringList names=test==2 ? QStringList{} : QStringList{"LSSTCam","DECam"};
  const QString expected=test==0 ? "DECam" : test==1 ? "LSSTCam" : "";
  dialog.setCameraNames(names);
  auto* selected=dialog.ui->cameraListWidget->currentItem();
  const bool selection=expected.isEmpty() ? selected==nullptr : selected && selected->text()==expected;
  const bool ok=module.current==expected && dialog.currentCameraName==expected && selection && dialog.controlsEnabled==!expected.isEmpty() && !dialog.ui->cameraListWidget->signalsBlocked();
  qInfo()<<(ok ? "PASS:" : "FAIL:")<<"case"<<test<<"module"<<module.current<<"dialog"<<dialog.currentCameraName<<"row"<<dialog.ui->cameraListWidget->currentRow()<<"enabled"<<dialog.controlsEnabled;
  failures+=!ok;
 }
 return failures ? 1:0;
}
'''.replace('METHOD',method)
flags=subprocess.check_output(['pkg-config','--cflags','--libs','Qt6Widgets'],text=True).split()
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'check.cpp';p.write_text(code)
 subprocess.run(['g++','-std=c++17',str(p),*flags,'-o',d+'/check'],check=True)
 subprocess.run([d+'/check'],check=True,env=dict(os.environ,QT_QPA_PLATFORM='offscreen'))
