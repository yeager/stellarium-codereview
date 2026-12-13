# Apply the south-azimuth reference once

**Severity: Medium**

`StelLocation::getAzimuthForLocation` applies the configured south-azimuth reference and returns a normalized bearing. ArchaeoLines added another 180 degrees while loading saved target coordinates and when either target coordinate changed. Its observer-location update path used the bearing directly, so enabling south azimuth made the line point in a different direction after editing or loading a target than after changing observer location.

The ArchaeoLines call sites now use the bearing as returned. A focused helper test checks that an eastward target produces 90 degrees with north azimuth and 270 degrees with south azimuth.

Validation: built `ArchaeoLines-static` and `testLocationDistance` with Qt 6. CTest passed (1/1).
