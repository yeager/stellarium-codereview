# 0006 — Preserve state on repeated CCD toggle requests

[Patch](../patches/0006-oculars-preserve-state-on-repeated-ccd-toggle.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

Calling `toggleCCD(true)` twice overwrites the saved main-view star scale with the camera-view scale. Disabling the mode then restores the wrong value. Calling `toggleCCD(false)` while already inactive also changes the star scale and can restore an unrelated field of view.

Return when the requested state already matches the current state. Application tests reproduced both star-scale errors before the fix.

## Files

- [plugins/Oculars/src/Oculars.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/Oculars/src/Oculars.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/oculars-runtime.py ccd-idempotent-toggle
```

Evidence:

- [before-ccd-idempotent-toggle.log](../evidence/runtime-tests/before-ccd-idempotent-toggle.log)
- [ccd-idempotent-toggle.log](../evidence/runtime-tests/ccd-idempotent-toggle.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.
