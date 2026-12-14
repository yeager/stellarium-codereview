# Reject unusable asteroid mean motions

**Severity: Low**

## Defect

The extended asteroid-elements parser accepted any finite positive mean motion. Conversion from degrees per day to radians per day could underflow to zero, or a very small value could make the derived perihelion time non-finite. `orbitFromSnapshot()` then used that value to construct the orbit, producing invalid dates and positions for the affected asteroid.

## Fix

Reject converted mean motions that are not positive and reject epoch records whose derived perihelion time is not finite.

## Validation

Added parser cases for a subnormal mean motion and a finite mean motion that overflows the derived perihelion time. `testAsteroidElementsParser` built and passed (5/5).
