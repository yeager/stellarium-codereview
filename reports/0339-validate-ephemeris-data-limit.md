# Validate the ephemeris data limit

**Severity: Medium**

`SolarSystem.ephemerisDataLimit` is a writable property used by scripts and the property manager. Its setter accepted arbitrary integers, while drawing used the value as a divisor and as the number of current-position markers to index. Zero could cause division by zero; negative or oversized values could produce invalid array sizing or indexing.

Clamp the property to 1–5, the supported object counts used by AstroCalc, and emit the effective value. The regression test covers non-positive values, counts 1, 2 and 5, and values above the supported maximum.

## Validation

- `testEphemerisDataLimit`: passed.
- `stelMain` and the focused test target built successfully.
- `git diff --check`: passed.
