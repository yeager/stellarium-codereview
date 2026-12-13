# Reject non-finite landscape texture coordinates

**Severity: Medium**

The old-style landscape side parser accepted `nan`, `inf`, and `-inf` because `QString::toFloat` reports successful conversion for these values. The coordinates were copied into the landscape texture-coordinate array and passed on for rendering.

Reject non-finite parsed values before updating the output parameters. The regression test also checks that a rejected side definition leaves those outputs unchanged.

## Validation

- Regression test failed before the fix for `nan`, `inf`, and `-inf`.
- `testLandscapeOldStyle`: passed.
- `git diff --check`: passed.
