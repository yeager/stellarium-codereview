# 0452 — Stabilize Mosaic Camera coordinate normalization

**Severity: Low**

Mosaic Camera normalizes finite gnomonic polygon coordinates by squaring them directly. Large but finite coordinates overflow the squared norm; normalization then collapses the vector to zero and the calculated camera field diameter becomes incorrect.

The chord-distance calculation now scales each point before normalization, avoiding overflow while preserving its direction.

## Validation

- Reproduced the previous normalization with `1e200`: the norm overflowed, the inverse norm became zero, and the normalized vector collapsed to `(0, 0, 0)`.
- Compiled `MosaicCamera.cpp` and `testMosaicCamera.cpp`, updated the Mosaic Camera archive, and relinked the focused test.
- Ran `QT_QPA_PLATFORM=offscreen plugins/MosaicCamera/src/testMosaicCamera`: PASS, 5 test cases, including opposite and identical points at `1e200` magnitude.
