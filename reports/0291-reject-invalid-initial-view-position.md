# Reject invalid initial view positions

**Severity: Medium**

`navigation/init_view_pos` is read from the user settings and passed to the view transform without checking its components. A zero vector is accepted, then normalized in `StelCore::lookAtJ2000`; normalizing it produces non-finite matrix values and can leave the initial view unusable. NaN or infinite settings have the same problem.

The startup path now checks that all three components are finite and that at least one is nonzero. Invalid values use the normal default direction `(1, 0, 0)` before they reach the transform.

## Validation

- `testInitialViewPosition`: 4 passed, 0 failed.
- Built `stelMain`, `stellarium`, and `testInitialViewPosition`.
