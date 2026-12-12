# Reject invalid screen-coordinate input

**Severity: Low**

## Defect

`getScreenXYFromAltAzi()` used the legacy angle parser without checking parse status or altitude range. Malformed input therefore returned pixel coordinates for the zero direction, and altitudes beyond ±90° could also produce a position.

## Fix

Validate both angles and the altitude range before projecting the direction. Invalid arguments now produce an empty map and a warning.

## Validation

- `script-invalid-screen-coordinates.py` checks valid input, malformed altitude and altitude 100°.
- All three runtime checks pass.
- `stellarium` builds successfully with Qt 6.11.2.
