# Use robust geodesics for location distances

**Severity: Medium**

## Finding

`StelLocation::distanceKm()` uses a first-order ellipsoid correction to a spherical distance. The approximation becomes unstable near antipodes. For a WGS84 Earth fixture, coordinates (0°, 0°) and (179.9°, 0°) return 20,026.376 km instead of 20,003.008 km. At (0°, −0.1°) and (179.999°, 0.1°), the error is about 33.466 km. These incorrect distances can mislead location comparisons and distance displays.

## Fix

Replace the approximation with GeographicLib's Karney inverse geodesic algorithm. Vendor the C implementation, header, and MIT license notice with Stellarium; no external build dependency is added. The routine handles exact and near antipodes and ordinary point pairs using the planet's equatorial radius and flattening.

## Validation

- `cmake -S . -B build-review-patch -DCMAKE_BUILD_TYPE=Release -DENABLE_QT6=ON -DBUILD_TESTING=OFF` configured successfully with Qt 6.11.2.
- `cmake --build build-review-patch --target stellarium --parallel 4` completed successfully.
- `python3 tests/runtime/location-geodesic-distance.py` compiled the vendored routine and checked four near-antipodal pairs plus an ordinary short distance against GeographicLib reference values. All five results matched within 1 μm.
- The [legacy output](../evidence/runtime-tests/before-location-geodesic.log) shows errors of 16–33 km for three near-antipodal cases. The [fixed output](../evidence/runtime-tests/after-location-geodesic.log) records the five passing cases.

Run the regression check with `STELLARIUM_SOURCE_DIR` set to the patched source checkout. It writes temporary compiler files under this repository, then removes them. The legacy values can be reproduced by compiling `tests/runtime/location-geodesic-before.c` with a C99 compiler and `-D_GNU_SOURCE -lm`.
