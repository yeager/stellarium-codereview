# Clamp pointer coordinates before spherical-mirror grid lookup

**Severity: Medium**

The spherical-mirror viewport effect converts mouse coordinates into distortion-grid indices without checking their bounds. Mouse moves and releases can arrive outside the widget while a button is held, producing negative or oversized indices and out-of-bounds reads from the grid.

Pointer positions are now scaled to framebuffer pixels and clamped to the viewport interior before grid lookup. The half-pixel inset keeps the final row and column within the interpolation cells.

Validation: `StelViewportEffect.cpp` compiled in the configured build. A standalone Qt 6 harness checked more than 50,000 points across and beyond every viewport edge and verified that all computed rows and columns remain within the distortion grid. The full `stelMain` target stops at an unrelated existing `SearchDialog.cpp` error (`StelJsonParser::writeAtomically` is undeclared).
