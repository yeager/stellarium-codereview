"""Compile StelLocation::distanceKm() and check exact antipodal coordinates."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile

source_dir = Path(os.environ.get("STELLARIUM_SOURCE_DIR", "/home/yeager/Dokument/ChatGPT/Github/stellarium-bugfix"))
source = (source_dir / "src/core/StelLocation.cpp").read_text()
start = source.index("double StelLocation::distanceKm(const Planet& planet,")
brace = source.index("{", start)
depth = 0
for end in range(brace, len(source)):
    if source[end] == "{":
        depth += 1
    elif source[end] == "}":
        depth -= 1
        if depth == 0:
            break
method = source[start:end + 1].replace("StelLocation::distanceKm", "distanceKm", 1)

if "--before" in sys.argv:
    marker = "\t\t// The general formula is singular for antipodal coordinates. Use the half-meridian distance."
    marker_start = method.index(marker)
    branch_start = method.rfind("\n\tconst double longitudeDifference", 0, marker_start)
    brace_start = method.index("{", branch_start)
    depth = 0
    for branch_end in range(brace_start, len(method)):
        if method[branch_end] == "{":
            depth += 1
        elif method[branch_end] == "}":
            depth -= 1
            if depth == 0:
                branch_end += 1
                break
    method = method[:branch_start] + method[branch_end:]

fixture = """#include <cmath>
#include <cstdio>
#define AU 149597870.691
struct Planet {
    double getOneMinusOblateness() const { return 1.0 - 1.0 / 298.257223563; }
    double getEquatorialRadius() const { return 6378.137 / AU; }
};
""" + method + """
int main()
{
    const Planet earth;
    const double expected = 20003.931459;
    const double nearbyExpected = 5.7475;
    const double latitudes[] = {0.0, 30.0, 90.0, -30.0};
    bool passed = true;
    const double nearby = distanceKm(earth, 18.0, 59.0, 18.1, 59.0);
    std::printf("nearby distance=%.6f km\\n", nearby);
    if (!std::isfinite(nearby) || std::abs(nearby - nearbyExpected) > 0.01)
        passed = false;
    for (double latitude : latitudes)
    {
        const double distance = distanceKm(earth, 0.0, latitude, 180.0, -latitude);
        std::printf("latitude=%.0f distance=%.6f km\\n", latitude, distance);
        if (!std::isfinite(distance) || std::abs(distance - expected) > 0.001)
            passed = false;
    }
    return passed ? 0 : 1;
}
"""
with tempfile.TemporaryDirectory(prefix="stellarium-antipodal-km-") as directory:
    cpp = Path(directory) / "test.cpp"
    executable = Path(directory) / "test"
    cpp.write_text(fixture)
    subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", str(cpp), "-o", str(executable)], check=True)
    result = subprocess.run([str(executable)], capture_output=True, text=True)
    print(result.stdout, end="")
    print("PASS: antipodal kilometer distances" if result.returncode == 0 else "FAIL: antipodal kilometer distances")
    sys.exit(result.returncode)
