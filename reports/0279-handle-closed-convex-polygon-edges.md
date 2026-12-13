# Handle repeated vertices in closed convex polygon rings

**Severity: Medium**

## Defect

A closed spherical polygon ring may repeat its first vertex as its last vertex. The closing edge then has a zero cross product. `sideHalfSpaceContains()` normalizes that zero vector, producing a non-finite normal; the half-space test consequently rejects a spherical cap that lies wholly inside the polygon. The polygon still passes `checkValid()`, so the input is accepted but containment returns a false negative.

## Fix

Treat a zero-normal edge whose endpoints point in the same direction as a redundant edge with no half-space constraint. Keep antipodal endpoints rejected. Add a regression test that validates a closed square ring and checks containment of a cap centered inside it.

## Validation

The regression test failed before the fix and passed afterward. The `testStelSphereGeometry` target built successfully; its focused regression and complete CTest target passed.
