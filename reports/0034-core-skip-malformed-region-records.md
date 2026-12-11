# 0034 — Skip malformed region records

[Patch](../patches/0034-core-skip-malformed-region-records.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`StelLocationMgr::loadRegions()` reads fields from a region-table line before confirming that the line has the required columns. A malformed record in a user override of `data/regions-geoscheme.tab` can crash Stellarium during startup.

Require three or four fields, a numeric region code, and nonempty planet and region names. Skip malformed records with a warning and continue loading valid entries. The optional fourth field remains optional.

In a private user directory, a region table containing a single malformed record makes the original application exit with code 139 before the startup script runs. With this patch, the application reaches the script and exits normally. The full build and all 37 test executables pass.

## Files

- [src/core/StelLocationMgr.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelLocationMgr.cpp)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/malformed-region-table.py
```

The helper starts Stellarium under a private Xvfb display with a temporary user directory and a malformed region-table override. It checks that the startup script runs and the process exits normally.

Evidence:

- [Before: startup crashes](../evidence/runtime-tests/before-region-table.log)
- [After: startup completes](../evidence/runtime-tests/after-region-table.log)
- [Full test suite](../evidence/ctest.log)

All 34 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Limits

The fixture checks the malformed-record path. It does not test every valid region-table field value or other data loaders.
