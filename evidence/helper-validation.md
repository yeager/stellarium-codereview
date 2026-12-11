# Helper validation

Checked on 2026-12-11. The source and build locations were supplied through `STELLARIUM_SOURCE_DIR` and `STELLARIUM_BUILD_DIR`. The last column records which series was checked; unchanged helpers were not rerun merely to update this table.

| Check | Result | Last checked series |
| --- | --- | --- |
| Patch/report/checksum verifier with working-tree comparison | Passed; 39 patches, 27 affected files | 0001–0039 |
| `oculars-settings.py` | Passed | 0001–0022 |
| `oculars-selection.py` | Three groups passed | 0001–0022 |
| `pointer-config-unit.py` | Nine cases passed | 0001–0022 |
| `mosaic-initialization.py` | Two UBSan cases passed | 0001–0022 |
| `oculars-runtime.py` | Seven application scenarios passed | 0001–0022 |
| `pointer-config-runtime.py` | Four application scenarios passed | 0001–0022 |
| `mosaic-camera-runtime.py` | Eight application scenarios passed | 0001–0025 |
| `mosaic-dialog-list.py` | Three Qt widget cases passed | 0001–0024 |
| `mosaic-dialog-input.py` | Real dialog edit reaches DECam and preserves LSSTCam | 0001–0025 |
| `cli-coordinate-whitespace.py` | Five CLI observer-location scenarios passed | 0001–0026 |
| `time-navigator-restore.py` | GUI controls follow restored defaults; original fails | 0001–0027 |
| `testObjectModuleIds` | Original crashes; guarded implementation passes | 0001–0028 |
| `testLocationDistance` | Original returns NaN; clamped implementation returns zero | 0001–0029 |
| `location-km.py` | Original NaN; patched zero; nearby distance preserved | 0001–0030 |
| `testLocationDistance` nearby case | Previous series returns 0.027976° for identical coordinates; fixed series returns zero | 0001–0031 |
| `testStelSphereGeometry` point cap case | Previous series NaN; fixed series passes | 0001–0032 |
| `malformed-country-table.py` | Original startup aborts; patched startup completes | 0001–0033 |
| `malformed-region-table.py` | Original startup crashes; patched startup completes | 0001–0034 |
| `location-save-failure.py` | File-open failure reproduced; fixed dialog state visually inspected | 0001–0035 |
| `location-delete-failure.py` | Failure preserves list/file; writable case deletes both | 0001–0036 |
| `location-edit-save.py` | One elevation edit enables saving; original stays disabled | 0001–0037 |
| `testDates::testInvalidISO8601Fields` | Original accepts February 30; patched parser rejects invalid fields | 0001–0038 |
| `testStelVertexArray::testIndexedTriangleCounts` | Old loop bound visits one triangle for six indices; patched regression checks all three indexed primitives | 0001–0039 |
| Existing CTest suite | All 37 test executables passed; see `ctest.log` | 0001–0039 |

Application helpers ran under Xvfb/X11 with software rendering and temporary user directories. Three general scenarios open the real Mosaic Camera dialog; the separate input scenario reopens it and edits a field. Before/after dialog frames were inspected for patches 0025 and 0027. Other rendering paths have not been visually audited. Extracted-code harnesses retain the limits stated in the reports.
