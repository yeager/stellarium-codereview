# 0448 — Fix old-style landscape opacity sampling

**Severity: Medium**

Calibrated old-style landscapes convert a normalized texture coordinate to a pixel column by casting the coordinate to `int` before multiplying by the image width. Coordinates below 1 therefore select column 0. A coordinate of 1 selects `width`, outside the image.

The sampler now scales before converting and clamps the result to the image bounds. Invalid widths and non-finite coordinates return column 0.

## Validation

- Reproduced the old calculation: at normalized X `0.5` and width `512`, it selects column `0`; at X `1.0`, it selects column `512`.
- Compiled `Landscape.cpp` and the `testLandscapeOldStyle` test source; updated the `stelMain` archive and relinked the test executable.
- Ran `QT_QPA_PLATFORM=offscreen src/testLandscapeOldStyle`: PASS, 5 test cases, including normalized coordinates 0, 0.5, 1, out-of-range values, and zero image width.
- A broader archive rebuild is blocked by a stale generated `StelLocationMgr` MOC file in the existing build directory. The changed translation unit and focused test compiled successfully.
