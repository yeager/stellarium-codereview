# Reject physically invalid binary orbits

**Severity: Medium**

`StarMgr::storeBinaryOrbitRecord()` rejected malformed and non-finite fields but accepted finite values that cannot describe the supported elliptic binary orbit. A zero period divides by zero in `Star::getBinaryOrbit()`. An eccentricity at or above 1 makes its true-anomaly calculation invalid. Nonpositive semimajor axis, barycenter distance, or component masses also produce invalid orbital state.

The loader now rejects nonpositive period, semimajor axis, barycenter distance, and component masses; eccentricity outside `[0, 1)`; zero component IDs; and records that use the same ID for both components.

Validation: `testBinaryOrbitData` passed all 6 tests, including finite invalid period, eccentricity, distance, mass, and duplicate-ID values. The test executable was linked against the rebuilt production `StarMgr.cpp` object. The standard build target remains blocked by an unrelated `SearchDialog.cpp` error (`StelJsonParser::writeAtomically` is undeclared).
