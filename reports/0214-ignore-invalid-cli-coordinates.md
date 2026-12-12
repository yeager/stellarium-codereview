# Ignore invalid command-line coordinates

**Severity: Medium**

## Defect

Invalid `--latitude` and `--longitude` strings were converted to negative zero by the legacy angle parser and stored as valid zero coordinates. For example, `--longitude invalid` replaced a configured 60° longitude with 0°. Latitudes beyond ±90° could also invalidate the CLI-selected location.

## Fix

Use the parser's status result before storing either coordinate. Ignore invalid values and reject latitudes outside ±90°.

## Validation

- `cli-invalid-coordinates.py` checks malformed latitude, malformed longitude and a 100° latitude against configured coordinates.
- The runtime test passes all three cases.
- `stellarium` builds successfully with Qt 6.11.2.
