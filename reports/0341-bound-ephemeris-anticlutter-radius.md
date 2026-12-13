# Bound the ephemeris anti-clutter radius

**Severity: Medium**

The anti-clutter pixel radius is exposed as a writable property, but only the dialog constrained it to 5–200. The setter also accepted values from saved configuration and scripts. `drawEphemerisMarkers()` squared this `int` value before converting it to `float`; values above 46340 overflowed signed integer arithmetic.

Clamp the setter input to the dialog's 5–200 range. The focused regression test covers both extremes and valid boundary values.

## Validation

- `testEphemerisLabelAntiClutter`: passed.
- `stelMain` and the focused test target built successfully.
- `git diff --check`: passed.
