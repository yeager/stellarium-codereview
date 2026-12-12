# Emit bounded astronomy factors

## Finding

`setAberrationFactor()` and `setParallaxFactor()` stored clamped values but emitted the original arguments. For inputs above their documented maximum, signal receivers observed a value different from the property returned by the getters.

## Change

Clamp each argument before comparison and emit the stored value. This keeps the signal and property consistent, including when a caller repeatedly supplies a value above the maximum.

## Verification

- Built `stelMain` and `testAstrometry` with Qt 6.11.2 and GCC 15.3.0.
- `testAstrometry`: 5 QtTest cases passed.
- `git diff --check` passed for the source change.
