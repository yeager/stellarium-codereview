# Clamp ephemeris marker step

**Severity: Medium**

`SolarSystem.setEphemerisDataStep()` is exposed to scripts and through a writable Qt property. The UI spin box rejects values below 1, but the setter accepted zero and negative values. The marker and date-label loops use this value as a modulo divisor, so zero causes a division-by-zero failure while ephemeris data is drawn or formatted.

The setter now clamps the value to 1 and stores and emits the effective value. A focused helper test covers zero, negative values, and preservation of valid positive values.

## Validation

- `testEphemerisDataStep`: passed (non-positive values clamp to 1; valid positive values are preserved).
- `git diff --check`: passed.
- Build: `testEphemerisDataStep` and `stelMain` built successfully.
