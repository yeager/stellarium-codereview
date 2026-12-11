"""Compile Stellarium's kilometer-distance function with a minimal Planet fixture."""
from support import SOURCE_DIR
from pathlib import Path
import subprocess,tempfile,sys
source=SOURCE_DIR/'src/core/StelLocation.cpp'
if '--baseline' in sys.argv:
    content=subprocess.check_output(['git','show','HEAD:src/core/StelLocation.cpp'],cwd=SOURCE_DIR,text=True)
else:
    content=source.read_text()
start=content.index('double StelLocation::distanceKm(const Planet& planet,')
brace=content.index('{',start)
depth=0
for end in range(brace,len(content)):
    if content[end]=='{':depth+=1
    elif content[end]=='}':
        depth-=1
        if depth==0:break
method=content[start:end+1].replace('StelLocation::distanceKm','distanceKm',1)
fixture='''#include <cmath>
#include <cstdio>
#define AU 149597870.691
struct Planet {
 double getOneMinusOblateness() const { return 1.0-1.0/298.257223563; }
 double getEquatorialRadius() const { return 6378.137/AU; }
};
'''+method+'''
int main() {
 Planet earth;
 double same=distanceKm(earth,18.0,59.0,18.0,59.0);
 double nearby=distanceKm(earth,18.0,59.0,18.1,59.0);
 std::printf("same=%g nearby=%g\\n",same,nearby);
 return (std::isfinite(same) && same==0.0 && std::isfinite(nearby) && nearby>0.0) ? 0 : 1;
}
'''
with tempfile.TemporaryDirectory(prefix='stellarium-location-km-') as directory:
    cpp=Path(directory)/'test.cpp';exe=Path(directory)/'test';cpp.write_text(fixture)
    subprocess.run(['g++','-std=c++17','-O2',str(cpp),'-o',str(exe)],check=True)
    result=subprocess.run([str(exe)],capture_output=True,text=True)
    print(result.stdout.strip())
    print('PASS: kilometer distance fixture' if result.returncode==0 else 'FAIL: kilometer distance fixture')
    sys.exit(result.returncode)
