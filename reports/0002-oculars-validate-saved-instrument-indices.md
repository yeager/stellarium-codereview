# 0002 — Validate saved instrument indices

[Patch](../patches/0002-oculars-validate-saved-instrument-indices.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

Startup loads saved indices without checking their upper bounds. `updateOcularReticle()` then indexes the eyepiece list unconditionally, including when it is empty. Setting `ready=false` does not prevent this call.

Bound saved indices by the loaded lists. Use -1 for an empty camera list and retain -1 for an unselected lens. Clear the reticle texture and return when no valid eyepiece is selected. Identified by code inspection and tested with extracted function bodies; startup crashes from this specific path have not been reproduced in the application.

## Files

- [plugins/Oculars/src/Oculars.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/Oculars/src/Oculars.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/oculars-settings.py
```

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

The reticle guard is extracted from production code. Saved-index boundary expressions are checked separately; this startup path has not been reproduced in the application.
