# 0040 — Reject invalid binary-orbit records before storing

[Patch](../patches/0040-core-reject-invalid-binary-orbit-records.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`StarMgr::loadBinaryOrbitalData()` inserted both star records before checking whether every field converted successfully. A malformed record with 18 columns could therefore leave entries in `binaryOrbitStarMap` even though the loader later logged and skipped it. An invalid primary ID was also converted to zero and inserted.

The loader now validates a record into a temporary structure and inserts both entries only after all conversions succeed. IDs use unsigned conversion, matching the `StarId` type and the Gaia source data.

## Reproduction and validation

The regression test stores one valid record, then tries malformed records with an invalid ID, invalid numeric data, and a missing column. Each malformed row is rejected and leaves the existing map unchanged. A valid row containing a large Gaia ID is accepted.

```bash
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testBinaryOrbitData"
```

The target builds successfully. All 38 CTest executables pass.

## Files

- `src/core/modules/StarMgr.cpp`
- `src/core/modules/StarMgr.hpp`
- `src/CMakeLists.txt`
- `src/tests/testBinaryOrbitData.cpp`

## Evidence

- [Focused regression result](../evidence/runtime-tests/after-binary-orbit-record.log)
- [Build result](../evidence/runtime-tests/binary-orbit-build.log)
- [Full CTest result](../evidence/runtime-tests/after-binary-orbit-record-ctest.log)

## Limit

The regression exercises the same record-storage helper used by the loader. It does not initialize `StarMgr` or reload the complete star catalog.
