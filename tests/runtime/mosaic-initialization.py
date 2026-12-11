"""Check production constructor/field initialization with UBSan and GUI/app stubs."""
from support import SOURCE_DIR, BUILD_DIR
from pathlib import Path
import re, subprocess, tempfile, sys
repo=SOURCE_DIR
cpp=(repo/'plugins/MosaicCamera/src/MosaicCamera.cpp').read_text()
hpp=(subprocess.check_output(['git','show','HEAD:plugins/MosaicCamera/src/MosaicCamera.hpp'],cwd=repo,text=True) if '--baseline' in sys.argv else (repo/'plugins/MosaicCamera/src/MosaicCamera.hpp').read_text())
start=cpp.index('MosaicCamera::MosaicCamera()');end=cpp.index('\n}',start)+2
constructor=cpp[start:end]
fields='\n'.join(re.search(r'bool '+name+r'[^;]*;',hpp).group() for name in ['flagShowMosaicCamera','flagShowButton'])
getters='\n'.join(re.search(r'bool '+name+r'\(\) const \{[^}]*\}',hpp).group() for name in ['isEnabled','getFlagShowButton'])
code=r'''
#include <cassert>
#include <cstring>
#include <new>
#include <cstdio>
#include <cstdlib>
#define NO_GUI
#define Q_NULLPTR nullptr
struct BaseGui { virtual ~BaseGui()=default; };
struct StelGui : BaseGui {};
struct StelApp {
 static StelApp& getInstance(){static StelApp app;return app;}
 void* getSettings(){return nullptr;} void* getCore(){return nullptr;}
 BaseGui* getGui(){static StelGui gui;return &gui;}
};
struct MosaicCamera {
 int* toolbarButton; void* conf; void* core; StelGui* gui;
 FIELDS
 void setObjectName(const char*){}
 MosaicCamera();
 GETTERS
};
CONSTRUCTOR
int main(int argc,char** argv){
 alignas(MosaicCamera) unsigned char storage[sizeof(MosaicCamera)];
 std::memset(storage,0xff,sizeof storage);
 auto* module=new(storage) MosaicCamera;
 if(argc>1 && std::atoi(argv[1])==1) assert(!module->getFlagShowButton());
 else assert(!module->isEnabled());
 module->~MosaicCamera();
 puts("PASS: flag initializes to false");
}
'''.replace('FIELDS',fields).replace('GETTERS',getters).replace('CONSTRUCTOR',constructor)
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'check.cpp';p.write_text(code)
 subprocess.run(['g++','-std=c++17','-fsanitize=undefined','-fno-sanitize-recover=all',str(p),'-o',d+'/check'],check=True)
 failures=0
 for field in range(2):
  result=subprocess.run([d+'/check',str(field)],capture_output=True,text=True)
  print('field',field,'exit',result.returncode,(result.stdout+result.stderr).strip())
  failures+=bool(result.returncode)
 sys.exit(bool(failures))
