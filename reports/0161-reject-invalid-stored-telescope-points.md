# Reject invalid stored telescope points

## Finding

The stored-point loader converted saved right ascension and declination values directly to doubles and passed them to `AngleSpinBox::setRadians()`. That setter stores the value without range or finiteness checks. A malformed `points.json` entry can therefore put a non-finite or out-of-range value into the slew controls and later send an invalid target to a telescope.

## Fix

Validate that each point has a name, finite RA in `[0, 2π)` radians, and finite declination in `[-π/2, π/2]` radians. Skip invalid entries while loading, leaving valid saved points available.

## Validation

- Built `testStoredPointCoordinates` and `TelescopeControl_gui` with Qt 6.11.2 and GCC 15.3.0.
- `testStoredPointCoordinates`: 4 QtTest cases passed, including boundary values, non-finite values, out-of-range values, non-numeric input, and unchanged outputs on failure.
- `git diff --check` passed.
