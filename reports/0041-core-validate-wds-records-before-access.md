# 0041 — Validate WDS records before accessing fields

[Patch](../patches/0041-core-validate-wds-records-before-access.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`StarMgr::loadWds()` read fields 0 through 4 without checking the split record length. A truncated tab-delimited row could index past the available fields. Numeric conversion failures for the observation year, position angle, or separation were also silently accepted as zero.

Parse the full five-field record first, validate conversions, then check for duplicate HIP IDs and store it. Invalid records are skipped before any field access beyond the validated shape.

## Reproduction and validation

The regression covers rows with four, three and two fields, plus a valid row from the bundled catalog format.

```bash
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStarCatalogRecords"
```

The `stelMain` and test targets build successfully. All 39 CTest executables pass.

## Files

- `src/core/modules/StarMgr.cpp`
- `src/core/modules/StarMgr.hpp`
- `src/CMakeLists.txt`
- `src/tests/testStarCatalogRecords.cpp`

## Evidence

- [Focused regression result](../evidence/runtime-tests/after-wds-record-validation.log)
- [Build result](../evidence/runtime-tests/wds-record-build.log)
- [Full CTest result](../evidence/runtime-tests/after-wds-record-validation-ctest.log)

## Limit

The regression tests the parser used by the loader. It does not initialize `StarMgr` or reload the complete double-star catalog.
