# Map all landscape horizon modes

Severity: Medium

`Landscape::createPolygonalHorizon()` listed `azGrad_zdGrad` twice in its mode-name table and omitted `azGrad_altGrad`. The parser therefore mapped the documented new-degree altitude mode to `invalid` and returned without loading the configured horizon polygon.

The name-to-enum index mapping now includes each of the six supported modes exactly once. Unknown names still map to `invalid`.

The new `testLandscapeHorizonMode` checks all six mode names and an unknown name. Both test methods pass (4 QtTest entries including setup and cleanup). The `stellarium` target builds successfully under Qt 6.11.2 / GCC 15.3.0.
