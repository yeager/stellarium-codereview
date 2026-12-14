# Reject nonpositive MPCORB mean motion

**Severity: Medium**

The fixed-width MPCORB importer accepted zero or negative mean daily motion. When the solar-system loader derives perihelion time from the mean anomaly, it divides by the converted mean motion; zero can therefore produce an infinite time value and an unusable orbit.

The importer now requires finite, positive mean motion. The orbit loader also skips entries with non-finite or nonpositive motion, protecting against invalid stored configuration. Tests cover positive, zero, negative, and infinite values.

Validation:

- `cmake --build . --target testSolarSystemEditor stelMain -j2` — passed.
- `QT_QPA_PLATFORM=offscreen ./testSolarSystemEditor testMpcMeanMotionMustBePositive` — passed.
- `QT_QPA_PLATFORM=offscreen ./testSolarSystemEditor` — 24 passed, 0 failed.
