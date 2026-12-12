# Fix antipodal location distances

**Severity: Medium**

## Finding

`StelLocation::distanceKm()` uses an ellipsoid formula with terms that become singular for antipodal coordinates. The result is materially wrong even though it remains finite. With a WGS84 Earth fixture, antipodes at latitude 0° returned 20,037.508 km instead of the half-meridian distance of about 20,003.931 km; at latitude 30° the result was 20,029.111 km.

## Fix

Detect antipodal coordinate pairs and calculate the half-meridian distance using the convergent eccentricity series. Other coordinate pairs continue through the existing formula.

## Validation

- The regression helper extracts and compiles the production method with a WGS84 fixture.
- Before the fix, four exact antipodal pairs fail the expected-distance check.
- After the fix, latitudes 0°, 30°, 90° and −30° return 20,003.931 km within 1 m. A nearby non-antipodal distance remains within 0.01 km of its previous value.
- `testLocationDistance` builds and passes. It does not cover ellipsoid distances; the standalone helper covers this case.

Run from this repository with `STELLARIUM_SOURCE_DIR` set to the patched source checkout:

```sh
python3 tests/runtime/location-km-antipodal.py --before  # expected to fail
python3 tests/runtime/location-km-antipodal.py           # expected to pass
```

The `--before` mode removes only the antipodal branch from the production method before compiling it. See [before output](../evidence/runtime-tests/before-antipodal-location-km.log) and [after output](../evidence/runtime-tests/after-antipodal-location-km.log).
