# Reject invalid TLE epochs

Severity: Medium

`Satellite::calculateEpochFromLine1()` detected invalid TLE epochs but only set the displayed epoch to `unknown`. The constructor continued creating the SGP4 propagator and marked the orbit valid, so malformed epoch values could feed invalid time data into satellite position calculations.

Validate the epoch fields before constructing the propagator. Reject invalid new satellites and leave the current propagator unchanged when an update contains an invalid epoch.

The regression test covers a valid line, an out-of-year day value, and a short line. The `testSatellites` target builds, and all 23 tests pass under Qt 6.11.2.
