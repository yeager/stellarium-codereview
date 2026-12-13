# 0451 — Cap MPC comet orbit validity before conversion

**Severity: Medium**

The MPC comet importer calculates half an orbital period, casts it to `int`, and only then caps the result at 1000 days. A valid finite record with perihelion distance `99 AU` and eccentricity `0.999999` produces a half-period near `1.8e14` days, outside the range of `int`.

The importer now checks whether the semimajor axis already implies the 1000-day cap before computing the period. Smaller values use the existing half-period rule, with finite checks before conversion.

## Validation

- Reproduced the previous conversion under `-fsanitize=float-cast-overflow`: the calculated half-period `1.79896e+14` is outside `int` range.
- Compiled `SolarSystemEditor.cpp` and the `testSolarSystemEditor` test source; rebuilt the static Solar System Editor library and test executable.
- Ran `QT_QPA_PLATFORM=offscreen plugins/SolarSystemEditor/src/test/testSolarSystemEditor`: PASS, 18 test cases. The new test checks a 516-day orbit and that the extreme finite orbit returns the 1000-day cap.
