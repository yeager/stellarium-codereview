# Check texture coordinate conversions independently

## Defect

The textured spherical region loader converts X and Y in one function call with a shared success flag. C++ does not specify which argument is evaluated first, so one invalid component can overwrite the failed conversion status from the other component. The loader can accept malformed texture coordinates.

## Change

Convert X and Y separately, check both results, then store the pair.

## Verification

- Before the change, `testLoadingRejectsInvalidTextureCoordinateComponents` failed because malformed texture coordinates were accepted by the spherical region loader.
- After the change, `cmake --build /tmp/stellarium-review-build --target testStelSphereGeometry -j4` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build -R '^testStelSphereGeometry$' --output-on-failure` passed.
- The regression test checks invalid X and invalid Y independently.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` passed all 45 test executables.
