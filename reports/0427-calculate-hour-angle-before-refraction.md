# Calculate hour angle from unrefracted coordinates

**Severity: Medium**

The Pointer Coordinates plugin converted the mouse position to apparent Alt/Az with atmospheric refraction enabled, then converted that vector back to equatorial coordinates with refraction disabled. This left the apparent altitude correction in the reported Hour Angle and declination.

The Hour Angle display now converts the original J2000 mouse vector directly to equatorial coordinates of date with refraction disabled before applying local sidereal time.

Validation: `PointerCoordinates-static` built successfully. The [Qt 6 harness](../tests/runtime/pointer-hour-angle-refraction.cpp), linked against the configured build's production `RefractionExtinction.cpp` object, reproduced a 21.81 arcminute declination shift at 1 degree geometric altitude when the apparent vector was treated as unrefracted.
