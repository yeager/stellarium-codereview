# Reject unknown spherical-region stream types

**Severity: Medium**

The `QDataStream` extractor for `SphericalRegionP` asserted on an unknown region type. A malformed or incompatible stream therefore aborted Debug builds instead of reporting a corrupt stream. The extractor also left the destination value unchanged on that path.

For unknown type values, clear the destination and set the stream status to `ReadCorruptData`. The regression test feeds type 255 and checks both results.

## Validation

- `testStelSphereGeometry`: passed.
- The test target and `stelMain` built successfully.
- `git diff --check`: passed.
