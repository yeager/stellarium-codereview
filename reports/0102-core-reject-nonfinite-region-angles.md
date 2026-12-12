# Reject non-finite spherical-region angles

## Finding

The spherical-region loader checked whether cap apertures and small-circle rotations converted to doubles, but did not reject NaN. A `CAP` region with a NaN aperture entered spherical-cap processing and crashed the geometry test process. A NaN small-circle angle could also reach integer step-count calculation.

## Fix

Require cap apertures and small-circle rotation angles to be finite before constructing or subdividing the geometry.

## Validation

Added regressions for NaN cap aperture and NaN small-circle rotation. Before the fix, the cap case crashed `testStelSphereGeometry` with SIGSEGV in spherical-cap processing. After the fix, both cases throw `std::runtime_error`. The complete geometry test executable passes: 27 passed, 0 failed.
