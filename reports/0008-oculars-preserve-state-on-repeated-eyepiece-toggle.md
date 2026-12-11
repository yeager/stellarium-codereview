# 0008 — Preserve state on repeated eyepiece toggle requests

[Patch](../patches/0008-oculars-preserve-state-on-repeated-eyepiece-toggle.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

Writing the `enableOcular` property twice with `true` replaces the saved main-view star scale and Milky Way saturation with their eyepiece-mode values. Leaving the mode then restores the wrong settings. Writing `false` while already inactive also restores stale settings.

Return when the requested state already matches the current state. The application test failed all three checks before the fix: repeated enable/disable must restore the original star scale and saturation, and a repeated disable must leave the current scale unchanged.

## Files

- [plugins/Oculars/src/Oculars.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/Oculars/src/Oculars.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/oculars-runtime.py ocular-idempotent-toggle
```

Evidence:

- [before-ocular-idempotent-toggle.log](../evidence/runtime-tests/before-ocular-idempotent-toggle.log)
- [ocular-idempotent-toggle.log](../evidence/runtime-tests/ocular-idempotent-toggle.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.
