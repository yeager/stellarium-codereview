# 0007 — Normalize rotations spanning multiple turns

[Patch](../patches/0007-oculars-normalize-multiple-turn-rotations.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

The camera and prism rotation handlers add or subtract 360 only once. Starting from zero, a rotation of 1085 degrees stores 725 instead of 5; -1085 stores -725 instead of -5.

Use `std::fmod(angle + amount, 360.0)` to reduce any number of turns while retaining the existing signed-angle convention. Application tests reproduced the incorrect positive/negative camera angles and positive prism angle before the fix.

## Files

- [plugins/Oculars/src/Oculars.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/Oculars/src/Oculars.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/oculars-runtime.py multi-turn-rotation
```

Evidence:

- [before-multi-turn-rotation.log](../evidence/runtime-tests/before-multi-turn-rotation.log)
- [multi-turn-rotation.log](../evidence/runtime-tests/multi-turn-rotation.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.
