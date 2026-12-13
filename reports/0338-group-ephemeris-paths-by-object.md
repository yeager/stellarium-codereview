# Keep ephemeris paths grouped by object

**Severity: Medium**

`drawEphemerisLine()` divided the ephemeris list into equal-sized blocks using `ephemerisDataLimit`. Generation can omit dates where an object's orbit data is invalid, so multi-object ephemerides do not always contain the same number of points per object. For example, a list with four points for one object and three for another was split into two blocks of three: the second path began with the final point of the first object's data, and the last point was dropped.

Build paths from consecutive entries with the same `PlanetP` identity. This preserves every generated point and prevents paths from joining different objects, including objects assigned the same marker color. A focused test checks object boundaries, unequal group sizes, and a one-point segment.

## Validation

- `testEphemerisLineSegments`: passed.
- `stelMain` and the focused test target built successfully.
- `git diff --check`: passed.
