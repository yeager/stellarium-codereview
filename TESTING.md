# Test setup

The recorded environment was Ubuntu 26.10, Qt 6.11.2, GCC 15.3.0 and Python 3.14. The build had GPSD and Exiv2 support. Install the dependencies described in Stellarium's `BUILDING.md`; the standalone helpers also require `g++`, `pkg-config`, Qt6Core and Qt6Widgets development files, and `xvfb-run` for application scenarios.

## Apply and build

Run from this review repository:

```bash
git clone https://github.com/Stellarium/stellarium.git ../stellarium
git -C ../stellarium checkout fbc3442a02e3bf33df6fccb0284cd010814b2058
export STELLARIUM_SOURCE_DIR="$(cd ../stellarium && pwd)"
export STELLARIUM_BUILD_DIR="$(pwd)/../stellarium-build"
python3 tests/verify_series.py --source "$STELLARIUM_SOURCE_DIR"
git -C "$STELLARIUM_SOURCE_DIR" apply "$PWD"/patches/*.patch
python3 tests/verify_series.py --source "$STELLARIUM_SOURCE_DIR" --compare-working-tree
cmake -S "$STELLARIUM_SOURCE_DIR" -B "$STELLARIUM_BUILD_DIR" -DENABLE_TESTING=ON
cmake --build "$STELLARIUM_BUILD_DIR" -j 6
QT_QPA_PLATFORM=offscreen ctest --test-dir "$STELLARIUM_BUILD_DIR" --output-on-failure -j 4
```

The manifest lists the base revision, affected files and SHA-256 checksum for every patch. The verifier applies the series to temporary copies of the base files. `--compare-working-tree` additionally compares the patched files byte for byte with the supplied checkout; it does not inspect unrelated files.

## Additional checks

```bash
python3 tests/runtime/oculars-settings.py
python3 tests/runtime/oculars-selection.py
python3 tests/runtime/oculars-runtime.py
python3 tests/runtime/pointer-config-unit.py
python3 tests/runtime/mosaic-initialization.py
python3 tests/runtime/pointer-config-runtime.py
python3 tests/runtime/mosaic-camera-runtime.py
python3 tests/runtime/cli-coordinate-whitespace.py
python3 tests/runtime/malformed-country-table.py
python3 tests/runtime/malformed-region-table.py
/usr/bin/python3 tests/runtime/location-save-failure.py
/usr/bin/python3 tests/runtime/location-delete-failure.py
/usr/bin/python3 tests/runtime/location-delete-failure.py --writable
/usr/bin/python3 tests/runtime/location-edit-save.py
python3 tests/runtime/location-km.py
/usr/bin/python3 tests/runtime/time-navigator-restore.py
python3 tests/runtime/mosaic-dialog-list.py
/usr/bin/python3 tests/runtime/mosaic-dialog-input.py
```

Application helpers use temporary user directories, Xvfb/X11, software rendering and the scripting API. They do not alter normal Stellarium settings. Runtime logs are written beside the helper and ignored by Git. These checks exercise application state and callbacks, not visual appearance.

The settings, selection and initialization harnesses extract production code and compile it with limited stubs. The reports distinguish these tests from full-application runs. The Mosaic Camera initialization harness uses UBSan; it is not a full-application sanitizer build.

For antipodal ellipsoid distances, run `python3 tests/runtime/location-km-antipodal.py`. The `--before` mode removes the fix branch from the production method and is expected to fail. The helper compiles the extracted method against a WGS84 fixture; it does not initialize the full planet model.

For the indexed vertex-array regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelVertexArray" testIndexedTriangleCounts`.

For the empty text UI enum regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TextUserInterface/src/testTuiNodeEnum"`.

For the old-style landscape validation regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testLandscapeOldStyle"`.

For the anonymous MPC comet-name regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/SolarSystemEditor/src/test/testSolarSystemEditor" testAnonymousMpcCometName`.

For the ISO date regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testDates" testInvalidISO8601Fields`.

## Before-fix evidence

Each report links to recorded failures where available. To rerun a Qt regression before its source fix, start from the recorded base plus preceding patches, apply only that patch's test-file hunks, build the relevant test executable, and run the test named in its report. For example, Git accepts `--include='src/tests/*'` to apply only test hunks. Apply the remaining source hunks before checking the fixed result.

`python3 tests/runtime/mosaic-initialization.py --baseline` extracts the visibility fields from the checkout's `HEAD` rather than the working tree. In the documented checkout, `HEAD` is the recorded unpatched base; both cases are expected to fail UBSan. Omitting `--baseline` tests the patched working tree.

`time-navigator-restore.py` requires `python3-xlib` and uses the same fixed 1024×768 English X11 layout as the Mosaic Camera input fixture. It launches its own Xvfb display.

## Evidence limits

The final full build and all 45 test executables passed. This does not establish that every GUI or hardware path works. Before/after dialog frames were inspected for patches 0025, 0027, 0035, 0036 and 0037. Other dialogs/rendering paths have not been visually audited, and no telescope/GPU hardware testing has been performed. Application logs in `evidence/runtime-tests/` are excerpts containing relevant test markers and failures; unrelated startup, location and hardware details are omitted. Source/build/home paths are replaced with placeholders.

For a debugger backtrace, set `STELLARIUM_TEST_GDB=1` when running the Mosaic Camera application helper. This requires GDB. The normal helper run does not use a debugger.

## Dialog input fixture

`mosaic-dialog-input.py` requires `python3-xlib` and starts its own Xvfb server before injecting input. The fixture uses a 1024×768 application window and an English interface. Its rotation-field coordinates are specific to the recorded font/layout; override `STELLARIUM_ROTATION_X` and `STELLARIUM_ROTATION_Y` when testing a different layout.

The general Mosaic Camera helper can save diagnostic frames when `STELLARIUM_TEST_SCREENSHOT_DIR` is set. For the fixed-location reopen fixture:

```bash
STELLARIUM_TEST_SCREENSHOT_DIR=/tmp/stellarium-dialog-check python3 tests/runtime/mosaic-camera-runtime.py dialog-reopen
```

`location-delete-failure.py` also requires ImageMagick `convert` and Tesseract for the list-row OCR check.

For the binary-orbit record regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testBinaryOrbitData"`.

For the WDS record parser regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStarCatalogRecords"`.

For the GCVS and WDS record parser regressions, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStarCatalogRecords"`.

For DSO catalog record validation, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testNebulaCatalogRecords"`. This includes the binary coordinate regression for NaN, infinity, and out-of-range declination.

For the empty location role regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testLocationDistance" createFromLineDefaultsEmptyRole`.

For the Exoplanets chart range regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testExoplanetChartRange"`.

For the Solar System Editor discovery-record regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/SolarSystemEditor/src/test/testSolarSystemEditor" testMinorPlanetDiscoveryRecords`.

For the packed permanent minor-planet number regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/SolarSystemEditor/src/test/testSolarSystemEditor" testPermanentMinorPlanetNumberDecoding`.

For the comet cross-reference discoverer regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/SolarSystemEditor/src/test/testSolarSystemEditor" testCometDiscoveryRecordWithEmptyField`.

For the invalid packed comet designation regression, run `QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/SolarSystemEditor/src/test/testSolarSystemEditor" testUnpackingComets`.

For the AngleMeasure invalid-endpoint regression, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testAngleMeasureGeometry
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/AngleMeasure/src/test/testAngleMeasureGeometry"
```

For tone-mapping parameter validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testPositiveFiniteValue
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testPositiveFiniteValue"
```

For dynamic Moon scale FOV limit validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testMoonScaleFovRange
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testMoonScaleFovRange"
```

For Solar System display scale validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testDisplayScale
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testDisplayScale"
```

For spherical mirror radius validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testSphericMirrorCalculator
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testSphericMirrorCalculator"
```

For concave OBJ face triangulation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target stelMain testStelOBJ
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelOBJ"
```

For tile credit serialization, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target stelMain testStelSkyImageTile
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelSkyImageTile"
```

For OctahedronPolygon JSON output, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target stelMain testStelSphereGeometry
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelSphereGeometry"
```

For sky image tile polygon serialization, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target stelMain testStelSkyImageTile
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelSkyImageTile"
```

For convex polygon JSON round trips, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target stelMain testStelSphereGeometry
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelSphereGeometry"
```

For spherical point JSON round trips, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target stelMain testStelSphereGeometry
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelSphereGeometry"
```

For spherical region JSON array roots, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target stelMain testStelSphereGeometry
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelSphereGeometry"
```

For HiPS release cache-version behavior, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target stelMain testHipsPropertyLine
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testHipsPropertyLine"
```

For UTM zone selection outside the Norway and Svalbard special bands, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target stelMain testLocationDistance
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testLocationDistance"
```

For Remote Control window dimension parsing, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target RemoteControl-static testRemoteControl
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/RemoteControl/src/test/testRemoteControl"
```

For finite Remote Control movement and view values, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target RemoteControl-static testRemoteControl
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/RemoteControl/src/test/testRemoteControl"
```

For satellite extra-data validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target Satellites-static testSatellites
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites"
```

For Time Navigator searches near the current time, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target TimeNavigator-static testTimeNavigatorExtremum
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TimeNavigator/src/test/testTimeNavigatorExtremum"
```

For meteor shower activity across solar longitude zero, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target MeteorShowers-static testMeteorShowers
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/MeteorShowers/src/test/testMeteorShowers"
```

For height queries on mesh maximum boundaries, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target Scenery3d-static testHeightmap
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testHeightmap"
```

For ADS-B aircraft coordinate validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target Planes-static testAircraftCoordinates
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testAircraftCoordinates"
```

For LensDistortionEstimator CSV fields containing commas, quotes, or line breaks, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target LensDistortionEstimator-static testLensDistortionCsv
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testLensDistortionCsv"
```

For conflict checks across multiple polygons in a NebulaTextures tile, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target NebulaTextures-static testNebulaTexturePolygonOverlap
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testNebulaTexturePolygonOverlap"
```

For NebulaTextures configuration persistence and write failures, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target NebulaTextures-static testTextureConfigManager
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testTextureConfigManager"
```

For invalid RemoteSync reconnect interval settings, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target RemoteSync-static testRemoteSyncReconnectInterval
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testRemoteSyncReconnectInterval"
```

For nova catalog declination validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target Novae-static testNovaCoordinates
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/Novae/src/test/testNovaCoordinates"
```

For angle parse status and malformed catalog coordinates, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testConversions Novae-static Supernovae-static Quasars-static Pulsars-static
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testConversions" testGetDecAngleReportsParseStatus
QT_QPA_PLATFORM=offscreen ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testConversions$' --output-on-failure
```

For negative and non-finite movement durations, run the focused Qt test and runtime script:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testMovementDuration
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testMovementDuration"
TMPDIR=/path/to/stellarium/.build-tmp \
STELLARIUM_SOURCE_DIR=/path/to/stellarium \
STELLARIUM_BUILD_DIR=/path/to/stellarium-build \
python3 tests/runtime/script-negative-movement-duration.py
```

For the MPC semimajor-axis range regression, run:

```bash
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/SolarSystemEditor/src/test/testSolarSystemEditor" testMpcOrbitalNumbersMustBeFinite
```

For invalid CLI latitude and longitude values, run with the source and build paths set to your checkouts. `TMPDIR` keeps temporary files under the workspace:

```bash
TMPDIR=/path/to/stellarium/.build-tmp \
STELLARIUM_SOURCE_DIR=/path/to/stellarium \
STELLARIUM_BUILD_DIR=/path/to/stellarium-build \
python3 tests/runtime/cli-invalid-coordinates.py
```

For invalid CLI option exit status, run with the source and build paths set as above:

```bash
TMPDIR=/path/to/stellarium/.build-tmp \
STELLARIUM_SOURCE_DIR=/path/to/stellarium \
STELLARIUM_BUILD_DIR=/path/to/stellarium-build \
python3 tests/runtime/cli-invalid-option-exit.py
```

For `moveToAltAzi` with equatorial mount mode selected, run with the same environment variables as above:

```bash
TMPDIR=/path/to/stellarium/.build-tmp \
STELLARIUM_SOURCE_DIR=/path/to/stellarium \
STELLARIUM_BUILD_DIR=/path/to/stellarium-build \
python3 tests/runtime/script-move-altazi-mount-mode.py
```

For shifted selected-object movement in Galactic mount mode, run with the same environment variables as above:

```bash
TMPDIR=/path/to/stellarium/.build-tmp \
STELLARIUM_SOURCE_DIR=/path/to/stellarium \
STELLARIUM_BUILD_DIR=/path/to/stellarium-build \
python3 tests/runtime/script-shifted-selected-object-mount-mode.py
```

For invalid coordinates passed to scripted movement methods, run:

```bash
python3 tests/runtime/script-invalid-coordinates.py
```

For invalid alt/az inputs to `getScreenXYFromAltAzi()`, run:

```bash
python3 tests/runtime/script-invalid-screen-coordinates.py
```

For malformed string coordinates passed to `loadSkyImage()`, run:

```bash
python3 tests/runtime/script-invalid-sky-image-coordinates.py
```

For satellite TLE/CSV field and truncated-update validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testSatellites
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites"
```


For the synchronized time timestamp overflow regression, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testTimeRateValidation stellarium
"$STELLARIUM_BUILD_DIR/src/testTimeRateValidation"
```


For the MPC finite-number regression, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testSolarSystemEditor stellarium
"$STELLARIUM_BUILD_DIR/plugins/SolarSystemEditor/src/test/testSolarSystemEditor"
```


For the SIMBAD coordinate validation regression, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testSimbadCoordinates stellarium
"$STELLARIUM_BUILD_DIR/src/testSimbadCoordinates"
```


For the imported pixel coordinate validation regression, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testLensDistortionCsv LensDistortionEstimator-static stellarium
"$STELLARIUM_BUILD_DIR/src/testLensDistortionCsv"
```


For the Exoplanet chart finite-point regression, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testExoplanetChartRange Exoplanets-static stellarium
"$STELLARIUM_BUILD_DIR/src/testExoplanetChartRange"
```


For non-finite coordinates in recent SIMBAD searches, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testSimbadRecentSearchCoordinates
"$STELLARIUM_BUILD_DIR/src/testSimbadRecentSearchCoordinates"
```


For GUI stylesheet pixel scaling, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelGuiStyle
"$STELLARIUM_BUILD_DIR/src/testStelGuiStyle"
```


For invalid exoplanet catalog coordinates, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testExoplanetCoordinates Exoplanets-static
"$STELLARIUM_BUILD_DIR/plugins/Exoplanets/src/test/testExoplanetCoordinates"
```


For the short Creative Commons license regression, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelSkyCultureMgr stelMain
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testStelSkyCultureMgr$' --output-on-failure
```


For the HTTP request body size overflow regression, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testRemoteControl RemoteControl-static
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testRemoteControl$' --output-on-failure
```


For fragmented HTTP request accounting, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testRemoteControl RemoteControl-static
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testRemoteControl$' --output-on-failure
```


For multipart Content-Type parameters, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testRemoteControl RemoteControl-static
"$STELLARIUM_BUILD_DIR/plugins/RemoteControl/src/test/testRemoteControl" testMultipartFile
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testRemoteControl$' --output-on-failure
```


For conflicting HTTP `Content-Length` headers, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testRemoteControl RemoteControl-static
"$STELLARIUM_BUILD_DIR/plugins/RemoteControl/src/test/testRemoteControl" testConflictingContentLengthsRejected
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testRemoteControl$' --output-on-failure
```


For the sporadic meteor-rate upper bound, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testSporadicMeteorRate
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testSporadicMeteorRate$' --output-on-failure
```

For ISO date year and Julian-day bounds, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testDates
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testDates$' --output-on-failure
```

For serialized location light-pollution round trips, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testLocationDistance
"$STELLARIUM_BUILD_DIR/src/testLocationDistance" serializeToLinePreservesLightPollution
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testLocationDistance$' --output-on-failure
```

For Astrometry.net submission response validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testPlateSolver
"$STELLARIUM_BUILD_DIR/plugins/NebulaTextures/src/testPlateSolver" parsesValidSubmissionId rejectsInvalidSubmissionIds
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testPlateSolver$' --output-on-failure
```

For TelescopeControl configuration validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target TelescopeControl_gui testTelescopeConfigurationValidation
"$STELLARIUM_BUILD_DIR/plugins/TelescopeControl/src/gui/test/testTelescopeConfigurationValidation"
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testTelescopeConfigurationValidation$' --output-on-failure
```

For partial JSON device writes, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelJsonParser
"$STELLARIUM_BUILD_DIR/src/testStelJsonParser" testWritePartialDevice
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testStelJsonParser$' --output-on-failure
```

For Unicode script output, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelScriptOutput
"$STELLARIUM_BUILD_DIR/src/testStelScriptOutput"
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testStelScriptOutput$' --output-on-failure
```

For satellite download file writes, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target Satellites-static testSatelliteDownloadWriter
"$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatelliteDownloadWriter"
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testSatelliteDownloadWriter$' --output-on-failure
```

For Lens Distortion Estimator image-size bounds, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target LensDistortionEstimator-static testLensImageSize
"$STELLARIUM_BUILD_DIR/src/testLensImageSize"
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testLensImageSize$' --output-on-failure
```

For equal-area projection singularity handling, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelProjector
"$STELLARIUM_BUILD_DIR/src/testStelProjector" testStelProjectorEqualArea
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testStelProjector$' --output-on-failure
```

For solar eclipse angle calculations, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testComputations
"$STELLARIUM_BUILD_DIR/src/testComputations" testClampedAcos
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testComputations$' --output-on-failure
```

For the Observability angular-separation rounding case, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target Observability-static testComputations
"$STELLARIUM_BUILD_DIR/src/testComputations" testClampedAcos
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testComputations$' --output-on-failure
```

For minor-planet phase-angle rounding, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testComputations
"$STELLARIUM_BUILD_DIR/src/testComputations" testClampedAcos
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testComputations$' --output-on-failure
```

For planetary phase and elongation angle rounding, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testComputations
"$STELLARIUM_BUILD_DIR/src/testComputations" testClampedAcos
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testComputations$' --output-on-failure
```

For closed convex polygon rings that repeat their first vertex, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelSphereGeometry
"$STELLARIUM_BUILD_DIR/src/testStelSphereGeometry" testClosedConvexPolygonIntersectsContainedCap
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testStelSphereGeometry$' --output-on-failure
```

For spherical-cap relative area overlap, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelSphereGeometry
"$STELLARIUM_BUILD_DIR/src/testStelSphereGeometry" testSphericalCapRelativeAreaOverlap
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testStelSphereGeometry$' --output-on-failure
```

For diameter overlap with full-sky caps, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelSphereGeometry
"$STELLARIUM_BUILD_DIR/src/testStelSphereGeometry" testFullSkyDiameterOverlap
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testStelSphereGeometry$' --output-on-failure
```

For antipodal great-circle endpoints, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelSphereGeometry
"$STELLARIUM_BUILD_DIR/src/testStelSphereGeometry" testGreatCircleIntersection
ctest --test-dir "$STELLARIUM_BUILD_DIR" -R '^testStelSphereGeometry$' --output-on-failure
```

For Mollweide round-trip accuracy near the poles, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelProjector
"$STELLARIUM_BUILD_DIR/src/testStelProjector" testStelProjectorMollweide
"$STELLARIUM_BUILD_DIR/src/testStelProjector"
```

For the satellite phase-angle roundoff regression, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testSatellites
"$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites" testSatellitePhaseAngleClampsRoundoff
"$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites"
```

For degenerate OBJ triangle rejection, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelOBJ
"$STELLARIUM_BUILD_DIR/src/testStelOBJ" rejectsDegenerateTriangles
"$STELLARIUM_BUILD_DIR/src/testStelOBJ"
```

For finite tangent generation on untextured OBJ faces, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelOBJ
"$STELLARIUM_BUILD_DIR/src/testStelOBJ" generatesFiniteTangentsWithoutTextureCoordinates
"$STELLARIUM_BUILD_DIR/src/testStelOBJ"
```

For cancelled OBJ normal fallback, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelOBJ
"$STELLARIUM_BUILD_DIR/src/testStelOBJ" generatesFiniteNormalsForOppositeWinding
"$STELLARIUM_BUILD_DIR/src/testStelOBJ"
```

For stale OBJ state after a failed filename load, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelOBJ
"$STELLARIUM_BUILD_DIR/src/testStelOBJ" failedFileLoadClearsPreviousObject
"$STELLARIUM_BUILD_DIR/src/testStelOBJ"
```

For malformed MTL illumination handling, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelOBJ
"$STELLARIUM_BUILD_DIR/src/testStelOBJ" rejectsNonNumericMaterialIllumination
valgrind --track-origins=yes --error-exitcode=99 "$STELLARIUM_BUILD_DIR/src/testStelOBJ" rejectsNonNumericMaterialIllumination
"$STELLARIUM_BUILD_DIR/src/testStelOBJ"
```

For unsupported HiPS order metadata, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testHipsOrder
"$STELLARIUM_BUILD_DIR/src/testHipsOrder"
```

For invalid configured initial view directions, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testInitialViewPosition
"$STELLARIUM_BUILD_DIR/src/testInitialViewPosition"
```

For saved FOV settings, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testMovementFovSettings
"$STELLARIUM_BUILD_DIR/src/testMovementFovSettings"
```

For Telescope TCP port parsing, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testTelescopeConfigurationValidation
"$STELLARIUM_BUILD_DIR/plugins/TelescopeControl/src/gui/test/testTelescopeConfigurationValidation"
```

For INDI and LX200 TCP endpoint validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testTelescopeConfigurationValidation TelescopeControl_INDI TelescopeControl_Lx200
"$STELLARIUM_BUILD_DIR/plugins/TelescopeControl/src/gui/test/testTelescopeConfigurationValidation"
```

For the maximum HTTP request-size boundary, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testRemoteControl
"$STELLARIUM_BUILD_DIR/plugins/RemoteControl/src/test/testRemoteControl" testMaximumRequestSizeParsesOrdinaryRequest
"$STELLARIUM_BUILD_DIR/plugins/RemoteControl/src/test/testRemoteControl"
```


For nonpositive HTTP request-size limits, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testRemoteControl
"$STELLARIUM_BUILD_DIR/plugins/RemoteControl/src/test/testRemoteControl" testNonpositiveRequestSizeUsesDefault
"$STELLARIUM_BUILD_DIR/plugins/RemoteControl/src/test/testRemoteControl"
```


For the Preetham atmosphere grid index limit, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testComputations
"$STELLARIUM_BUILD_DIR/src/testComputations" testAtmosphereGridFitsUnsignedShortIndices
"$STELLARIUM_BUILD_DIR/src/testComputations"
```


For Satellite orbit setting validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testSatellites
"$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites" testSatelliteOrbitSettingsBounds
"$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites"
```


For Satellite import changes, build and run the Satellites test suite:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testSatellites stellarium
"$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites"
```


For custom spheric-mirror grid parsing, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testComputations
"$STELLARIUM_BUILD_DIR/src/testComputations" testSphericMirrorDistortionGridInput
"$STELLARIUM_BUILD_DIR/src/testComputations"
```


For Alpaca response envelope validation, run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testTelescopeControl_Alpaca
"$STELLARIUM_BUILD_DIR/plugins/TelescopeControl/src/Alpaca/test/testTelescopeControl_Alpaca" validatesAlpacaResponseEnvelope
"$STELLARIUM_BUILD_DIR/plugins/TelescopeControl/src/Alpaca/test/testTelescopeControl_Alpaca"
```


For atomic satellite source parsing, build and run the Satellites test suite:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testSatellites stellarium
"$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites" testParseDataFileResult
"$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites"
```


For AstroCalc CSV field escaping, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testAstroCalcCsv stellarium
"$STELLARIUM_BUILD_DIR/src/testAstroCalcCsv"
```


For Satellite flare CSV field escaping, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testSatellites stellarium
"$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites" testSatelliteCsvFieldEscaping
"$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites"
```


For persistent JSON write paths, build the application and run the JSON parser tests:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelJsonParser stellarium
"$STELLARIUM_BUILD_DIR/src/testStelJsonParser"
```


For streamed star catalog downloads, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testCatalogDownload stellarium
"$STELLARIUM_BUILD_DIR/src/testCatalogDownload"
```


For saved dialog geometry parsing, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelDialogConfig stellarium
"$STELLARIUM_BUILD_DIR/src/testStelDialogConfig"
```


For asteroid epoch table validation, including subnormal mean motion and non-finite perihelion-time rejection, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testAsteroidElementsParser stellarium
"$STELLARIUM_BUILD_DIR/src/testAsteroidElementsParser"
```


For observing list JSON validation, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testObsListJsonParser stellarium
"$STELLARIUM_BUILD_DIR/src/testObsListJsonParser"
```


For persistent custom object JSON parsing, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testCustomObjectJsonParser stellarium
"$STELLARIUM_BUILD_DIR/src/testCustomObjectJsonParser"
```


For star catalog configuration parsing, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStarCatalogConfigParser stellarium
"$STELLARIUM_BUILD_DIR/src/testStarCatalogConfigParser"
```


For saved telescope slew points parsing, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStoredPointsJsonParser stellarium
"$STELLARIUM_BUILD_DIR/plugins/TelescopeControl/src/gui/test/testStoredPointsJsonParser"
```


For Telescope Control configuration JSON, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testTelescopeConfigurationValidation stellarium
"$STELLARIUM_BUILD_DIR/plugins/TelescopeControl/src/gui/test/testTelescopeConfigurationValidation"
```


For empty spherical polygon contours, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelSphereGeometry stellarium
"$STELLARIUM_BUILD_DIR/src/testStelSphereGeometry" testOctahedronPolygon
```


For paths with fewer than two points, build the application target:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target stellarium
```

`StelPainter` requires an active OpenGL context, so this patch has no focused headless runtime test.


For empty great-circle vertex arrays, build the application target:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target stellarium
```

`StelPainter` requires an active OpenGL context, so this patch has no focused headless runtime test.


For empty convex polygon operations, build and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testStelSphereGeometry stellarium
TMPDIR="$PWD/.build-tmp" "$STELLARIUM_BUILD_DIR/src/testStelSphereGeometry" testEmptyConvexPolygonOperations
```


For the star search region bounds, build and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testStarCatalogRecords stellarium
TMPDIR="$PWD/.build-tmp" "$STELLARIUM_BUILD_DIR/src/testStarCatalogRecords" searchBoundsIncludeEveryDirectionAroundCenter
```


For star catalog zone table validation, build and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testStarCatalogRecords stellarium
TMPDIR="$PWD/.build-tmp" "$STELLARIUM_BUILD_DIR/src/testStarCatalogRecords" validatesStarCatalogZoneTable
```


For star catalog zone size validation, build and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testStarCatalogRecords stellarium
TMPDIR="$PWD/.build-tmp" "$STELLARIUM_BUILD_DIR/src/testStarCatalogRecords" validatesStarCatalogZoneSizes
```

For star catalog checksum chunking, build and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testStarCatalogRecords stellarium
TMPDIR="$PWD/.build-tmp" "$STELLARIUM_BUILD_DIR/src/testStarCatalogRecords" hashesCatalogDataInBoundedChunks
```

For rejected star catalog file cleanup, build and run under Valgrind:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testStarCatalogRecords stellarium
TMPDIR="$PWD/.build-tmp" valgrind --quiet --leak-check=full --errors-for-leak-kinds=definite --error-exitcode=99 "$STELLARIUM_BUILD_DIR/src/testStarCatalogRecords" rejectsTruncatedStarCatalogHeader
```

For geodesic triangle leaf traversal, build and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testStarCatalogRecords stellarium
TMPDIR="$PWD/.build-tmp" "$STELLARIUM_BUILD_DIR/src/testStarCatalogRecords" visitsOnlyAllocatedGeodesicTriangleLevels
```

For short triangle fans, build and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testStelVertexArray
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelVertexArray" testShortTriangleFans
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelVertexArray"
```

For search result selection bounds, build and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testSearchResultSorting
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testSearchResultSorting" emptySelectionRecoversWhenResultsArrive
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testSearchResultSorting"
```

For TUI date month steps across year boundaries, build and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testTuiNodeDateTime
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TextUserInterface/src/testTuiNodeDateTime" monthStepChangesYearAtBoundary
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TextUserInterface/src/testTuiNodeDateTime"
```

For numeric entry in TUI date fields, build and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testTuiNodeDateTime
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TextUserInterface/src/testTuiNodeDateTime" numericInputEditsSelectedMonth
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TextUserInterface/src/testTuiNodeDateTime"
```

For TUI double entry, build and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testTuiNodeNumeric
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TextUserInterface/src/testTuiNodeNumeric" doubleDigitReplacesInitialValue
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TextUserInterface/src/testTuiNodeNumeric"
```

For TUI boolean signal counts, configure and run:

```bash
TMPDIR="$PWD/.build-tmp" cmake -S "$STELLARIUM_SOURCE_DIR" -B "$STELLARIUM_BUILD_DIR" -DENABLE_TESTING=ON
TMPDIR="$PWD/.build-tmp" cmake --build "$STELLARIUM_BUILD_DIR" --target testTuiNodeBool
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TextUserInterface/src/testTuiNodeBool"
```


For TUI month and year adjustment at month ends and the 1582 calendar cutover, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testTuiNodeDateTime
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TextUserInterface/src/testTuiNodeDateTime"
```

The regression tests cover January 31 to February, leap day to a non-leap year, numeric year entry from leap day, and the missing October 5–14 dates in 1582. All four fail without the patch and pass with it.


For INDI coordinate availability and missing-coordinate handling, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testINDIConnection
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TelescopeControl/src/INDI/test/testINDIConnection"
```

The regression case checks connected devices with no coordinate property, a one-value coordinate vector, and a complete right ascension/declination pair. The first case reproduces SIGSEGV before patch 0532.


For numeric TUI month and day entry at month ends and the Gregorian cutover, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testTuiNodeDateTime
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/TextUserInterface/src/testTuiNodeDateTime"
```

The added tests cover entering February from January 31, day 31 in leap-year February, and day 10 in October 1582. All three fail before patch 0533.


For INI string roundtrips, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelIniParser
"$STELLARIUM_BUILD_DIR/src/testStelIniParser"
```

The regression tests cover comment-like suffixes, surrounding whitespace, embedded line breaks, and literal encoding-marker text.


For the RTS2 reply lifecycle fix, build the plugin target:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target TelescopeControl_Rts2
```

There is no RTS2 client network-error test harness in this patch series; the fix adds deferred deletion to the existing error return paths.


For the legacy INI marker compatibility regression, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelIniParser
"$STELLARIUM_BUILD_DIR/src/testStelIniParser"
```

The added case confirms that a pre-existing marker-like string with valid Base64 text remains unchanged.


For plugin extension ownership, build the core target:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target stelMain
```

No focused extension ownership test currently exists.


For RTS2 request timeouts, build the plugin and run the shared stalled-request test:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target TelescopeControl_Rts2
"$STELLARIUM_BUILD_DIR/plugins/Exoplanets/src/test/testExoplanetRequestTimeout"
```

The test verifies that the shared timeout aborts a stalled HTTP request. The RTS2 client has no integration test for a stalled endpoint.




For the polar horizon rise/set degeneracy, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testComputations
"$STELLARIUM_BUILD_DIR/src/testComputations" testRiseSetHourAngleAtPoles
"$STELLARIUM_BUILD_DIR/src/testComputations"
```

The regression covers both geographic poles and a nearby latitude.


For rise/set availability flags, build and run:

```bash
cmake --build "$STELLARIUM_BUILD_DIR" --target testComputations
"$STELLARIUM_BUILD_DIR/src/testComputations" testRiseSetEventStatusFlags
"$STELLARIUM_BUILD_DIR/src/testComputations"
```

The tests cover circumpolar and never-rises flags, plus date-specific rise and set statuses.


For plate-solver cancellation, build and run:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target testPlateSolver
"$STELLARIUM_BUILD_DIR/plugins/NebulaTextures/src/testPlateSolver" cancellationDisconnectsRepliesBeforeAborting
"$STELLARIUM_BUILD_DIR/plugins/NebulaTextures/src/testPlateSolver"
```

The regression uses two fake replies whose abort operation emits `finished` synchronously.


For Scenery3d cancellation, build and run:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target Scenery3d-static testSceneLoadCancellation
"$STELLARIUM_BUILD_DIR/plugins/Scenery3d/src/test/testSceneLoadCancellation"
```

The test is also suitable for a ThreadSanitizer build. `report_thread_leaks=0` suppresses a QtTest watchdog-thread leak report; no data-race reports were emitted with the atomic implementation.


For module property registration and unload handling, build and run:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelPropertyMgr
"$STELLARIUM_BUILD_DIR/src/testStelPropertyMgr"
```


For the shared stalled-network-reply timeout used by star-catalog downloads, build and run:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target testExoplanetRequestTimeout
"$STELLARIUM_BUILD_DIR/plugins/Exoplanets/src/test/testExoplanetRequestTimeout"
```

The test uses a local server that accepts but does not answer the request.


For the landscape archive writer, build and run:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target testLandscapeArchiveWriter
"$STELLARIUM_BUILD_DIR/src/testLandscapeArchiveWriter"
```


For Sky Culture Maker archive entry writes, build and run:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target testScmArchiveExtractionPath
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/SkyCultureMaker/src/test/testScmArchiveExtractionPath"
```

This covers short writes and write failures. The optional converter integration is disabled in the recorded build.

For Mercator poles, build and run the focused projection test:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target testStelProjector
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelProjector" testStelProjectorMercator
```

For stalled network replies, the shared timeout test also exercises the timeout used by the satellite import dialog:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target testExoplanetRequestTimeout
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/Exoplanets/src/test/testExoplanetRequestTimeout"
```

For early options supplied through `STEL_OPTS`, run:

```sh
STEL_OPTS="--user-dir $STELLARIUM_BUILD_DIR/stel-opts-user-dir --version" "$STELLARIUM_BUILD_DIR/src/stellarium"
```

The requested directory should be created before the version command exits.

For empty Remote Control service responses, build and run:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target testRemoteControl
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/RemoteControl/src/test/testRemoteControl" testEmptyApiResponse
```

For solar system import persistence, build and run:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target testSolarSystemEditor
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/SolarSystemEditor/src/test/testSolarSystemEditor" testConfigurationUpdateFailurePreservesDestination
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/SolarSystemEditor/src/test/testSolarSystemEditor" testConfigurationUpdateSuccessReplacesDestination
```

For TLE line ID validation, build and run:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target testSatellites
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/plugins/Satellites/src/test/testSatellites" testMismatchedTleIdsRejected
```

For the spherical mirror image distance fallback, build and run:

```sh
cmake --build "$STELLARIUM_BUILD_DIR" --target testSphericMirrorCalculator
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testSphericMirrorCalculator"
```

The tiny spherical mirror image distance cases are included in `testSphericMirrorCalculator`; run the same target documented for patch 0560.
