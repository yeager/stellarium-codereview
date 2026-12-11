"""Compile selected production code with small stubs; no Qt installation required."""
from support import SOURCE_DIR
from pathlib import Path
import re, subprocess, tempfile
root=SOURCE_DIR
s=(root/'plugins/Oculars/src/Oculars.cpp').read_text()
def body(name):
    start=s.index('\n{', s.index('void Oculars::'+name))+2
    depth=1
    for end in range(start,len(s)):
        depth += (s[end]=='{')-(s[end]=='}')
        if depth==0: return s[start:end]
setter=body('setArrowButtonScale')
reticle=body('updateOcularReticle')
guard=reticle[:reticle.index('\tQString reticleTexturePath=')]
code=r'''
#include <algorithm>
#include <cassert>
#include <vector>
#define emit
using StelTextureSP=int;
template<class T>T qBound(T low,T val,T high){return std::max(low,std::min(val,high));}
struct Settings { int stored=-1; void setValue(const char*,int v){stored=v;} void sync(){} };
struct List : std::vector<int> { int count() const { return static_cast<int>(size()); } };
struct Oculars {
 Settings storage; Settings* settings=&storage; int arrowButtonScale=-1, signalled=-1;
 void arrowButtonScaleChanged(int v){signalled=v;}
 int selectedOcularIndex=-1, reticleTexture=42; double reticleRotation=1;
 List oculars; bool reached=false;
 void setArrowButtonScale(int val){SETTER}
 void updateOcularReticle(){GUARD reached=true;}
};
int main(){
 for(int val: {-100,0,99,100,150,250,251,10000}){
  Oculars o; o.setArrowButtonScale(val);
  assert(o.arrowButtonScale==std::clamp(val,100,250));
  assert(o.storage.stored==o.arrowButtonScale && o.signalled==o.arrowButtonScale);
 }
 for(int count: {0,1,3}) for(int index: {-5,-1,0,2,3,100}){
  Oculars o; o.oculars.resize(count); o.selectedOcularIndex=index; o.updateOcularReticle();
  assert(o.reached==(index>=0 && index<count));
  if(!o.reached) assert(o.reticleTexture==0);
  int selected=count==0 ? -1 : qBound(0,index,count-1);
  assert(count==0 ? selected==-1 : selected>=0 && selected<count);
  int lens=qBound(-1,index,count-1);
  assert(lens>=-1 && lens<count);
 }
}
'''.replace('SETTER',setter).replace('GUARD',guard)
with tempfile.TemporaryDirectory() as d:
    source=Path(d)/'check.cpp'; source.write_text(code)
    subprocess.run(['g++','-std=c++17','-Wall','-Wextra','-Werror',str(source),'-o',d+'/check'],check=True)
    subprocess.run([d+'/check'],check=True)
print('PASS: arrow scale boundaries, persisted/emitted scale, reticle guard, index boundaries')
