# 0019 — Initialize Mosaic Camera visibility flags

[Patch](../patches/0019-mosaic-camera-initialize-visibility-flags.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`flagShowMosaicCamera` and `flagShowButton` have no initializer. `enableMosaicCamera()` compares its requested state against `flagShowMosaicCamera` before assigning it. The getters can also read uninitialized values.

Initialize both fields to `false`. A UBSan harness compiles the production constructor, field declarations, and getters with app/GUI stubs. It constructs the object in prefilled storage and tests each getter separately: both baseline cases report an invalid bool load; both fixed cases pass. This is not a full-application sanitizer run. Application startup tests separately confirm saved/default visibility and normal next/previous camera selection.

## Files

- [plugins/MosaicCamera/src/MosaicCamera.hpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/MosaicCamera/src/MosaicCamera.hpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/mosaic-initialization.py --baseline
python3 tests/runtime/mosaic-initialization.py
python3 tests/runtime/pointer-config-runtime.py
```

Evidence:

- [before-mosaic-initialization.log](../evidence/runtime-tests/before-mosaic-initialization.log)
- [after-mosaic-initialization.log](../evidence/runtime-tests/after-mosaic-initialization.log)
- [pointer-config-quoted-pair.log](../evidence/runtime-tests/pointer-config-quoted-pair.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

`--baseline` is expected to fail UBSan. The sanitizer harness extracts the production constructor, fields and getters with app/GUI stubs; it is not a full-application sanitizer build.
