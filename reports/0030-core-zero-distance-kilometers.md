# 0030 — Return zero kilometers for identical coordinates

[Patch](../patches/0030-core-zero-distance-kilometers.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`StelLocation::distanceKm()` uses an ellipsoidal distance formula whose intermediate values divide by zero when both locations are identical. The function returns NaN instead of zero. It is called by nearby-location selection, aircraft distance calculations, and ArchaeoLines.

Return zero before entering the formula when both coordinate pairs match. The existing ellipsoidal calculation remains in use for distinct coordinates.

An extracted-code fixture compiles the production function with a minimal Earth-shaped Planet stub. With the original source, identical coordinates produce NaN and a nearby pair produces 5.7475 km. With this patch, the corresponding outputs are zero and 5.7475 km. The full build and all 37 test executables pass.

## Files

- [src/core/StelLocation.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelLocation.cpp)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/location-km.py --baseline
python3 tests/runtime/location-km.py
```

The baseline command reads `StelLocation.cpp` from the source checkout's `HEAD`. It is expected to fail in the documented checkout. The second command reads the patched working tree.

Evidence:

- [Before: NaN distance](../evidence/runtime-tests/before-location-km.log)
- [After: zero distance](../evidence/runtime-tests/after-location-km.log)
- [Full test suite](../evidence/ctest.log)

All 30 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Limits

The fixture uses the production function with a small stub for the two Planet properties it reads. It does not initialize Stellarium's full planet model or exercise the callers' UI behavior. The patch addresses exactly matching coordinates; it does not change other singular cases in the ellipsoidal formula.
