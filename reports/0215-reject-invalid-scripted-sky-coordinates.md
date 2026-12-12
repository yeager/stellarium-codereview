# Reject invalid scripted sky coordinates

**Severity: Medium**

## Defect

The scripted movement methods passed `getDecAngle()` results directly to the movement manager. Because parser failures return negative zero, a malformed coordinate could move the view toward zero coordinates. Declinations and latitudes beyond ±90° were also accepted. The methods cleared the current selection before processing the coordinates.

## Fix

Check parser status and the latitude range before clearing the selection or starting movement. Invalid calls now log a warning and leave the view unchanged.

## Validation

- `script-invalid-coordinates.py` checks malformed RA/Dec, declination 100°, malformed altitude and galactic latitude 100°.
- All four runtime checks pass.
- `stellarium` builds successfully with Qt 6.11.2.
