# 0477: Reject non-finite Mosaic Camera settings

Severity: Low

Mosaic Camera accepted NaN and infinity for camera right ascension, declination, and rotation through saved settings and public setters. The draw path uses these values in trigonometric projection calculations, which can produce invalid overlay geometry.

Ignore non-finite setter values and retain each camera's initialized value when a saved setting is non-finite.

Validation: `MosaicCamera-static` built successfully. `testMosaicCamera` passed 6/6 QtTest cases, including NaN and positive and negative infinity fallback checks.
