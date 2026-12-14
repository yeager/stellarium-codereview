# Handle polar horizon degeneracy

Severity: Low

## Finding

With atmospheric refraction disabled, an observer at either geographic pole and an object at declination 0° have constant geometric altitude 0°. At a requested horizon altitude of 0°, the rise/set equation has both numerator and denominator equal to zero. Floating-point cosine leaves a tiny nonzero denominator, so the current calculation returns `cosH0 = 0` and reports rise and set roughly six sidereal hours apart, although the object never crosses the horizon.

## Fix

Treat a near-zero numerator and denominator as a degenerate horizon contact and classify it as no distinct crossing. Ordinary near-pole cases with a nonzero denominator retain the normal calculation.

## Validation

The new test failed before the fix for both poles (`cosH0` was 0 instead of the no-crossing sentinel) and passes after the fix. The complete `testComputations` target passed in the validation build; the regression itself passed for both poles and a nearby latitude.
