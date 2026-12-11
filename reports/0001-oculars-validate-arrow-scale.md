# 0001 — Validate the navigation arrow scale

[Patch](../patches/0001-oculars-validate-arrow-scale.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`arrow_scale=0` produces zero-height arrow pixmaps. The setter accepts values outside the configuration dialog's 100–250 range, and the panel reads the unchecked setting directly.

Clamp the value to 100–250, persist and emit the clamped value, load it before constructing the dialog/panel, and use the validated getter in the panel. This handles invalid values; it does not establish why a previously saved value became zero.

Source: [Stellarium common problems](https://github.com/Stellarium/stellarium/wiki/Common-Problems-for-the-current-version#problems-with-the-oculars-plugin).

## Files

- [plugins/Oculars/src/Oculars.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/Oculars/src/Oculars.cpp)
- [plugins/Oculars/src/gui/OcularsGuiPanel.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/Oculars/src/gui/OcularsGuiPanel.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/oculars-settings.py
```

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

The scale setter is extracted from production code and compiled with stubs. The arrow artwork is not visually checked.
