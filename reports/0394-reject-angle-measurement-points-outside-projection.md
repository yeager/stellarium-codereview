# Reject angle measurement points outside the projection

**Severity: Medium**

In angle measurement mode, failed `StelProjector::unProject()` calls left the previous endpoint in place, but the click or drag still updated measurement state. With Orthographic projection, clicking outside the projected sky disk after a prior measurement could therefore reuse stale coordinates and produce a wrong result.

Clicks and drag updates now commit both equatorial and horizontal points only when both unprojections succeed. The same guard is used in pan-and-select mode. The click adjustment also retains its original valid point if its follow-up unprojection fails.

Validation: `AngleMeasure-static` and `testAngleMeasureGeometry` built successfully. The focused failed-unprojection test passed, and CTest passed (1/1). A full GUI interaction was not exercised.
