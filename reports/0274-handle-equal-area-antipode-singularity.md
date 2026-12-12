# Handle the equal-area antipode singularity

**Severity: Medium**

## Finding

The equal-area projector computed `sqrt(2 / (r * (r - z)))`. At the exact antipode, `(0, 0, 1)`, this evaluates to infinity and multiplies zero coordinates, producing NaNs. The same expression loses precision for directions very close to the antipode. The GLSL transform had the same singularity.

## Fix

Use the algebraically equivalent conjugate form when `z > 0`, which avoids subtracting nearly equal values. Reject the zero vector and exact antipode with a finite clipped sentinel in the CPU transform and matching GPU shader logic.

## Validation

Added regression checks for the zero vector, exact antipode, and a nearby valid direction. Built `testStelProjector`; the Equal Area case and full projector test target passed.
