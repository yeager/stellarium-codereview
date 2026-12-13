# Bound satellite orbit settings

**Severity: Medium**

Satellite orbit settings are read from configuration and exposed as writable properties. They were not validated outside the dialog controls. A zero `orbit_segment_duration` reaches `computeOrbitPoints()`, where elapsed time is divided by that value before conversion to an integer. Very large segment and duration values can also overflow the integer calculation of the orbit time span or demand excessive orbit samples.

Settings loaded from disk and values passed through the public setters are now clamped to the ranges used by the dialog: 3–9000 orbit segments, 0–50 fade segments, 1–120 seconds per segment and 1–5 line thickness. The positive duration prevents division by zero, and the segment-duration product remains within the `int` range.

## Validation

- Confirmed the zero-duration path reaches `diffTime.getDblSeconds() / orbitLineSegmentDuration` in `Satellite::computeOrbitPoints()`.
- Built `testSatellites` and `stellarium`.
- `testSatelliteOrbitSettingsBounds`: 3 passed, 0 failed.
- Full `testSatellites`: 27 passed, 0 failed.
