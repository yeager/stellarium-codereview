# 0449 — Preserve digits in MPC minor-planet names

**Severity: Medium**

The numbered-minor-planet importer removes every digit from the captured MPC name. A long-format name such as `1992 QB1` is therefore stored as `QB`, changing the object's displayed and searchable identity.

The importer now removes only a trailing eight-digit discovery date. Digits elsewhere in the name are preserved.

## Validation

- Reproduced the previous cleanup: `1992 QB1 20100822` became `QB`.
- Compiled `SolarSystemEditor.cpp` and the `testSolarSystemEditor` test source; rebuilt the static Solar System Editor library and test executable.
- Ran `QT_QPA_PLATFORM=offscreen plugins/SolarSystemEditor/src/test/testSolarSystemEditor`: PASS, 17 test cases, including preservation of `1992 QB1` and removal of the trailing date from `Cruithne   20100822`.
