# Validate Solar System display scales

**Severity: Medium**

## Finding

The Moon, minor-body, planet, and Sun display scale setters accepted non-finite and out-of-range values from settings and writable Qt properties. NaN passed through `fuzzyEquals` and was stored; for enabled scale options it was then assigned to `Planet::setSphereScale()`, producing invalid model transforms and rendering.

## Change

Validate each scale against its finite range in the corresponding view-dialog control before storing or applying it. Invalid values leave the current scale unchanged.

## Verification

- Built `stelMain` with Qt 6.11.2 and GCC 15.3.0.
- `testDisplayScale` passed for valid lower and upper bounds, zero, negative, over-limit, NaN, and infinity values.
