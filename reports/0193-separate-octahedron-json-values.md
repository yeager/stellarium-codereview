# Separate OctahedronPolygon JSON values

**Severity: Low**

## Finding

`OctahedronPolygon::toJson()` concatenates the eight side arrays without commas. It also concatenates multiple contours within a side without separators. Polygons with populated sides therefore produce invalid JSON.

## Change

Add commas between sides and between contours. A regression test parses the output for a polygon spanning multiple sides and a polygon containing a hole, and checks the eight-side array structure.

## Verification

- Before the fix, the regression test failed with a JSON parse error: `missing value separator`.
- Built `stelMain` and `testStelSphereGeometry` with Qt 6.11.2 and GCC 15.3.0.
- The full `testStelSphereGeometry` executable passed all 33 cases after the fix.
