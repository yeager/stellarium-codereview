# Reject invalid Sky Culture Maker territory coordinates

**Severity: Medium**

The GeoJSON loader converted coordinate values with `QJsonValue::toDouble()` without checking their JSON type or geographic range. Non-numeric values convert to zero, so a malformed ring could be imported as a different, valid-looking polygon.

The loader now skips a ring if longitude or latitude is non-numeric, non-finite, or outside the GeoJSON longitude and latitude ranges. It retains valid rings.

Validation: `SkyCultureMaker-static` built. The `testScmSCLoader` cases for malformed strings, out-of-range coordinates, and a valid polygon passed in CTest. The full CMake test target rebuild is blocked by an unrelated existing `SearchDialog.cpp` error (`StelJsonParser::writeAtomically` is undeclared); the test was linked against the current plugin archive and the existing `stelMain` archive.
