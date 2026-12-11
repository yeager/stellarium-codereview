# Guard spherical mirror tangent derivatives

## Defect

The spherical mirror derivative overload differentiated a ray/sphere intersection by dividing by the square root of its discriminant. At a tangent ray, the discriminant is zero; the routine returned success with non-finite derivatives. `StelViewportEffect` uses these derivatives to calculate mesh vertex area, so this value can propagate into rendering.

## Change

Keep tangent positions valid in the position-only overload, and reject negative sphere-intersection discriminants there. In the derivative overload, reject zero or negative discriminants before differentiation and reject tangent or non-intersecting dome hits before their derivative divisions.

## Verification

- A regression uses the default mirror geometry with a tangent ray. The previous derivative implementation returned success with a non-finite derivative; the fixed implementation rejects the singular derivative and leaves outputs finite.
- The position-only overload still accepts the same tangent position.
- Built `buildTests`, including the new `testSphericMirrorCalculator` target, with Qt 6.11.2 and GCC 15.3.0.
- Full CTest suite: 49/49 passed.

No screenshot is needed for this numerical edge case.
