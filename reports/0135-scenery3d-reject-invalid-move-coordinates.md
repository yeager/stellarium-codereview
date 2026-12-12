# Reject invalid Scenery3D move coordinates

## Finding

The Scenery3D Remote Control `move` endpoint accepted a request when any coordinate parsed successfully. A malformed or non-finite value in another supplied coordinate was still copied into the movement vector and applied to the scene.

## Change

Allow omitted axes as zero, but require every supplied axis to parse as a finite number. Reject the request without changing the movement vector when a supplied value is invalid.

## Validation

Built `Scenery3d-static` and `testScenery3dMove` with Qt 6.11.2. All eight tests passed, covering one or three supplied axes, no axes, invalid text, NaN, and infinity.
