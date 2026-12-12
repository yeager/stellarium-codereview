# Reject impossible nova declinations

**Severity: Medium**

## Defect

The Novae catalog loader required RA and Dec fields but accepted declinations outside the physical sky range. For example, `Dec: "100d"` was converted to a unit vector and the nova was marked initialized, placing it at an unintended sky position.

## Fix

Validate that parsed RA and Dec are finite and that declination is within ±90 degrees before computing the position or initializing the nova.

## Validation

- `testNovaCoordinates` covers both declination limits, values outside them, and non-finite coordinates.
- `Novae-static` builds successfully with Qt 6.11.2.
- `testNovaCoordinates` passes: 5 checks, 0 failures.
