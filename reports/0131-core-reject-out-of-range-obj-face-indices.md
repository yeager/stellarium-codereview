# Reject out-of-range OBJ face indices

## Finding

The OBJ face parser indexed position, texture-coordinate, and normal arrays without checking that face indices referred to data already parsed. Zero and out-of-range indices could reach `QList::at()` and trigger an assertion or undefined access while loading a scene.

## Change

Validate required indices for each face format before reading vertex data. Invalid faces now fail OBJ loading cleanly.

## Validation

Built `testStelOBJ` with Qt 6.11.2. All eight test cases passed: valid triangle loading and rejection of zero, too-large, relative-underflow, texture, and normal indices.
