# Packaged helper validation

Checked on 2026-12-11 against base `fbc3442a02e3bf33df6fccb0284cd010814b2058` with all 22 patches applied. The source and build locations were supplied through `STELLARIUM_SOURCE_DIR` and `STELLARIUM_BUILD_DIR`.

| Check | Result |
| --- | --- |
| Patch/report/checksum verifier with working-tree comparison | Passed; 22 patches and 14 affected files |
| `oculars-settings.py` | Passed |
| `oculars-selection.py` | All three groups passed |
| `pointer-config-unit.py` | All nine cases passed |
| `mosaic-initialization.py` | Both UBSan cases passed |
| `oculars-runtime.py` | All seven application scenarios passed |
| `pointer-config-runtime.py` | All four application scenarios passed |
| `mosaic-camera-runtime.py` | All five application scenarios passed |
| Existing CTest suite | All 35 test executables passed; see `ctest.log` |

Application helpers ran under Xvfb/X11 with software rendering and temporary user directories. No manual visual inspection was performed. Extracted-code harnesses retain the limits stated in the reports.
