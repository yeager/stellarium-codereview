# Validate dynamic Moon scale FOV limits

**Severity: Medium**

## Finding

The dynamic Moon scale limits are loaded from settings and exposed as writable Qt properties, but their setters accepted non-finite values. With a NaN limit, both FOV comparisons in `SolarSystem::update()` are false, so interpolation computes a NaN scale and passes it to the Moon model. This can produce invalid model transforms and hide or corrupt the Moon rendering.

## Change

Validate both limits before storing them. Accept only finite values within the ranges exposed by the view dialog, with at least one degree between the minimum and maximum. Invalid values leave the current setting unchanged.

## Verification

- Built `stelMain` with Qt 6.11.2 and GCC 15.3.0.
- `testMoonScaleFovRange` passed for valid boundaries, equal and reversed limits, too-small gaps, out-of-range values, NaN, and infinity.
