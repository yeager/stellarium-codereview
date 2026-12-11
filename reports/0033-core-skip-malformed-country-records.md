# 0033 — Skip malformed country records

[Patch](../patches/0033-core-skip-malformed-country-records.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`StelLocationMgr::loadCountries()` reads each country-table line as two tab-separated fields and accesses the second field without checking its presence. A malformed record in a user override of `data/iso3166.tab` can abort Stellarium during startup. The loader also accepts empty codes or country names.

Require exactly two nonempty fields before inserting the record. Skip invalid lines with a warning and continue loading valid entries.

In a private user directory, a country table containing a single malformed record makes the original application exit with code 134 before the startup script runs. With this patch, the application reaches the script and exits normally. A second local run with one valid and one malformed record loaded the valid entry and started normally. The full build and all 37 test executables pass.

## Files

- [src/core/StelLocationMgr.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelLocationMgr.cpp)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/malformed-country-table.py
```

The helper starts Stellarium under a private Xvfb display with a temporary user directory and a malformed country-table override. It checks that the startup script runs and the process exits normally.

Evidence:

- [Before: startup aborts](../evidence/runtime-tests/before-country-table.log)
- [After: startup completes](../evidence/runtime-tests/after-country-table.log)
- [Full test suite](../evidence/ctest.log)

All 33 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Limits

The fixture checks the malformed-record path. The mixed valid/malformed check was run locally but is not part of the published helper. It does not test every country-table field value or other data loaders.
