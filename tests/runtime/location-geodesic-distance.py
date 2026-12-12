"""Compile and check Stellarium's vendored GeographicLib geodesic routine."""
from pathlib import Path
import os
import subprocess
import tempfile

review = Path(__file__).resolve().parents[2]
source = Path(os.environ.get("STELLARIUM_SOURCE_DIR", review.parent / "stellarium-clean-review-2"))
core = source / "src/core"
test = Path(__file__).with_suffix(".c")

with tempfile.TemporaryDirectory(prefix="location-geodesic-", dir=review) as build_dir:
    build = Path(build_dir)
    executable = build / "location-geodesic-distance"
    environment = os.environ.copy()
    environment["TMPDIR"] = str(build)
    subprocess.run(
        ["gcc", "-std=c99", "-O2", "-Wall", "-Wextra", "-I", str(core),
         str(test), str(core / "geodesic.c"), "-lm", "-o", str(executable)],
        check=True, env=environment,
    )
    subprocess.run([str(executable)], check=True)
