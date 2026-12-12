# Save satellite catalogs atomically

Severity: Medium

`Satellites::saveDataMap()` removed the existing catalog before opening the replacement. It then returned success without checking whether the JSON write completed. A failed or short write could therefore destroy the last saved satellite catalog while reporting success.

Write through `StelJsonParser::writeAtomically()`, which commits a complete temporary file before replacing the catalog and returns failure otherwise.

Validation: `testSatellites` built and all 13 QtTest entries passed. The atomic writer's successful and failed replacement paths are covered by `testStelJsonParser`, which passed all 7 entries. Build environment: Qt 6.11.2 / GCC 15.3.0.
