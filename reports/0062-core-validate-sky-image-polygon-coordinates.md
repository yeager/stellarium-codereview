# Validate HiPS image polygon coordinates

## Defect

`StelSkyImageTile::loadFromQVariantMap()` indexes each world and texture polygon vertex as if it always contained two values. Malformed input can therefore access a missing element. The loader also reuses one conversion-status flag for both coordinates, so a failed first coordinate can be hidden by a valid second coordinate. Polygon vertex counts were enforced only by assertions.

## Change

Require four vertices per polygon and two numeric components per vertex. Validate each coordinate conversion independently and reject malformed input with `std::runtime_error` before constructing the spherical polygon.

## Verification

- `cmake --build /tmp/stellarium-review-build --target testStelSkyImageTile -j4` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build -R '^testStelSkyImageTile$' --output-on-failure` passed.
- Regression tests call the same map loader with short vertex lists, wrong polygon sizes, and invalid RA, Dec, X and Y values.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` passed all 45 test executables.
