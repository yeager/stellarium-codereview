# Reject invalid MPC minor-planet orbits

**Severity: Medium**

## Defect

The MPCORB parser accepted minor-planet eccentricities at or above 1 and nonpositive semimajor axes. Minor-planet orbits are expected to be elliptic. An eccentricity above 1 with a positive semimajor axis produces a negative perihelion distance; when the orbit is evaluated, the hyperbolic branch asserts because its derived semimajor axis is negative. At eccentricity 1, the orbit position routine does not initialize its result coordinates.

## Fix

Reject MPC minor-planet records unless eccentricity is in `[0, 1)` and semimajor axis is positive.

## Validation

- `SolarSystemEditor-static` — built successfully.
- The new MPC orbit validation cases — passed in a standalone check.
- `testSolarSystemEditor` could not link: the existing `Vts.cpp` object references `CLIProcessor::argsGetOptionWithArg` with a signature not provided by the linked `stelMain` archive. The failure is outside the changed files.
