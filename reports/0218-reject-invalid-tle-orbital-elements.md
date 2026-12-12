# Reject invalid TLE orbital elements

Severity: Medium

The Satellites plugin accepted TLEs with unparsable or out-of-range inclination and eccentricity fields, and with zero or non-finite mean motion. `calculateSatDataFromLine2()` divides by mean motion, so zero can produce infinite perigee and apogee values. The object was then marked as initialized with its orbit valid.

Validate the line 2 orbital fields before constructing the propagator. Invalid updates leave the existing propagator intact; invalid new records are not initialized.

`testSatellites` now checks a valid line and malformed, zero, and out-of-range orbital fields. The `testSatellites` target builds and all 23 tests pass under Qt 6.11.2.
