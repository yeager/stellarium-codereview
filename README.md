# Stellarium source review

Local source fixes for [Stellarium](https://github.com/Stellarium/stellarium), with an English report for every patch. Changes are kept in this repository; no pull requests or issues are opened against the upstream project.

## Scope

- C++ source code and related regression tests.
- Constellation text changes are out of scope.
- Patch files and reports are written in English.

## Review base

Patches apply to Stellarium commit [`fbc3442a02e3bf33df6fccb0284cd010814b2058`](https://github.com/Stellarium/stellarium/commit/fbc3442a02e3bf33df6fccb0284cd010814b2058). Apply them in the order listed in [`series`](series). [`manifest.json`](manifest.json) records each patch checksum, changed paths, and report.

## Validation

The recorded review environment is Ubuntu 26.10, Qt 6.11.2, GCC 15.3.0, with GPSD and Exiv2 support. The latest full CTest run recorded 82 passing tests; eight other tests could not run because their executables were not built in that configuration. See [TESTING.md](TESTING.md) for setup, commands, and the limits of the recorded checks. Sanitized command output is available in [`evidence/`](evidence/).

The patch-series verifier checks checksums, reports, and ordered application. Run it with:

```sh
python3 tests/verify_series.py
```

Swedish localization findings are listed separately in the [language review](reports/swedish-language-review-2026-12.md).

## Patch reports

Each report describes the observed defect, the fix, and the available validation. Expand a range to browse its reports and patches.

<details>
<summary>0001–0050</summary>

| ID | Report | Patch |
| --- | --- | --- |
| 0001 | [Validate the navigation arrow scale](reports/0001-oculars-validate-arrow-scale.md) | [patch](patches/0001-oculars-validate-arrow-scale.patch) |
| 0002 | [Validate saved instrument indices](reports/0002-oculars-validate-saved-instrument-indices.md) | [patch](patches/0002-oculars-validate-saved-instrument-indices.patch) |
| 0003 | [Fix instrument navigation and eyepiece selection](reports/0003-oculars-safe-instrument-navigation.md) | [patch](patches/0003-oculars-safe-instrument-navigation.patch) |
| 0004 | [Guard rotation without a camera](reports/0004-oculars-guard-rotation-without-camera.md) | [patch](patches/0004-oculars-guard-rotation-without-camera.patch) |
| 0005 | [Handle panel updates without a telescope](reports/0005-oculars-panel-without-telescope.md) | [patch](patches/0005-oculars-panel-without-telescope.patch) |
| 0006 | [Preserve state on repeated CCD toggle requests](reports/0006-oculars-preserve-state-on-repeated-ccd-toggle.md) | [patch](patches/0006-oculars-preserve-state-on-repeated-ccd-toggle.patch) |
| 0007 | [Normalize rotations spanning multiple turns](reports/0007-oculars-normalize-multiple-turn-rotations.md) | [patch](patches/0007-oculars-normalize-multiple-turn-rotations.patch) |
| 0008 | [Preserve state on repeated eyepiece toggle requests](reports/0008-oculars-preserve-state-on-repeated-eyepiece-toggle.md) | [patch](patches/0008-oculars-preserve-state-on-repeated-eyepiece-toggle.patch) |
| 0009 | [Handle coincident circles with equal radii](reports/0009-core-handle-coincident-equal-circles.md) | [patch](patches/0009-core-handle-coincident-equal-circles.patch) |
| 0010 | [Compare numeric version segments](reports/0010-core-compare-numeric-version-segments.md) | [patch](patches/0010-core-compare-numeric-version-segments.patch) |
| 0011 | [Convert negative Julian days to valid clock times](reports/0011-core-normalize-negative-julian-time.md) | [patch](patches/0011-core-normalize-negative-julian-time.patch) |
| 0012 | [Normalize the month before rolling days](reports/0012-core-normalize-month-before-day-rollover.md) | [patch](patches/0012-core-normalize-month-before-day-rollover.patch) |
| 0013 | [Sort numeric prefixes before suffixes](reports/0013-core-sort-numeric-prefixes-before-suffixes.md) | [patch](patches/0013-core-sort-numeric-prefixes-before-suffixes.patch) |
| 0014 | [Compare numeric runs without integer conversion](reports/0014-core-compare-numeric-runs-without-integer-overflow.md) | [patch](patches/0014-core-compare-numeric-runs-without-integer-overflow.patch) |
| 0015 | [Preserve Qt's calendar when converting Julian days](reports/0015-core-preserve-qt-calendar-in-julian-day-conversion.md) | [patch](patches/0015-core-preserve-qt-calendar-in-julian-day-conversion.patch) |
| 0016 | [Carry rounded seconds in adaptive hour labels](reports/0016-core-carry-rounded-adaptive-hour-labels.md) | [patch](patches/0016-core-carry-rounded-adaptive-hour-labels.patch) |
| 0017 | [Preserve hundredths in adaptive degree labels](reports/0017-core-preserve-adaptive-degree-label-precision.md) | [patch](patches/0017-core-preserve-adaptive-degree-label-precision.patch) |
| 0018 | [Validate Pointer Coordinates custom positions](reports/0018-pointer-coordinates-validate-custom-position.md) | [patch](patches/0018-pointer-coordinates-validate-custom-position.patch) |
| 0019 | [Initialize Mosaic Camera visibility flags](reports/0019-mosaic-camera-initialize-visibility-flags.md) | [patch](patches/0019-mosaic-camera-initialize-visibility-flags.patch) |
| 0020 | [Handle empty Mosaic Camera lists](reports/0020-mosaic-camera-handle-empty-camera-lists.md) | [patch](patches/0020-mosaic-camera-handle-empty-camera-lists.patch) |
| 0021 | [Replace a stale saved Mosaic Camera selection](reports/0021-mosaic-camera-replace-stale-saved-selection.md) | [patch](patches/0021-mosaic-camera-replace-stale-saved-selection.patch) |
| 0022 | [Apply Mosaic Camera defaults immediately](reports/0022-mosaic-camera-apply-restored-settings-immediately.md) | [patch](patches/0022-mosaic-camera-apply-restored-settings-immediately.patch) |
| 0023 | [Preserve the selected camera when populating the dialog](reports/0023-mosaic-camera-preserve-selection-when-populating-dialog.md) | [patch](patches/0023-mosaic-camera-preserve-selection-when-populating-dialog.patch) |
| 0024 | [Guard dialog updates while replacing the camera list](reports/0024-mosaic-camera-guard-dialog-updates-during-list-replacement.md) | [patch](patches/0024-mosaic-camera-guard-dialog-updates-during-list-replacement.patch) |
| 0025 | [Refresh the camera dialog when shown](reports/0025-mosaic-camera-refresh-dialog-when-shown.md) | [patch](patches/0025-mosaic-camera-refresh-dialog-when-shown.patch) |
| 0026 | [Trim coordinate input before parsing](reports/0026-core-trim-coordinate-input-before-parsing.md) | [patch](patches/0026-core-trim-coordinate-input-before-parsing.patch) |
| 0027 | [Refresh Time Navigator controls after restoring defaults](reports/0027-time-navigator-refresh-controls-after-restoring-defaults.md) | [patch](patches/0027-time-navigator-refresh-controls-after-restoring-defaults.patch) |
| 0028 | [Reject malformed object module identifiers](reports/0028-core-reject-malformed-object-module-ids.md) | [patch](patches/0028-core-reject-malformed-object-module-ids.patch) |
| 0029 | [Clamp the location distance cosine](reports/0029-core-clamp-location-angular-distance.md) | [patch](patches/0029-core-clamp-location-angular-distance.patch) |
| 0030 | [Return zero kilometers for identical coordinates](reports/0030-core-zero-distance-kilometers.md) | [patch](patches/0030-core-zero-distance-kilometers.patch) |
| 0031 | [Use haversine for nearby location distances](reports/0031-core-use-haversine-for-nearby-locations.md) | [patch](patches/0031-core-use-haversine-for-nearby-locations.patch) |
| 0032 | [Handle coincident zero-radius spherical caps](reports/0032-core-handle-coincident-point-caps.md) | [patch](patches/0032-core-handle-coincident-point-caps.patch) |
| 0033 | [Skip malformed country records](reports/0033-core-skip-malformed-country-records.md) | [patch](patches/0033-core-skip-malformed-country-records.patch) |
| 0034 | [Skip malformed region records](reports/0034-core-skip-malformed-region-records.md) | [patch](patches/0034-core-skip-malformed-region-records.patch) |
| 0035 | [Preserve the location list when saving fails](reports/0035-core-preserve-location-list-on-save-failure.md) | [patch](patches/0035-core-preserve-location-list-on-save-failure.patch) |
| 0036 | [Preserve the location list when deletion fails](reports/0036-core-preserve-location-list-on-delete-failure.md) | [patch](patches/0036-core-preserve-location-list-on-delete-failure.patch) |
| 0037 | [Recheck save eligibility after clearing a location name](reports/0037-gui-recheck-location-after-clearing-name.md) | [patch](patches/0037-gui-recheck-location-after-clearing-name.patch) |
| 0038 | [Reject invalid ISO date and time fields](reports/0038-core-reject-invalid-iso-dates.md) | [patch](patches/0038-core-reject-invalid-iso-dates.patch) |
| 0039 | [Use index counts for indexed vertex arrays](reports/0039-core-use-index-count-for-vertex-arrays.md) | [patch](patches/0039-core-use-index-count-for-vertex-arrays.patch) |
| 0040 | [Reject invalid binary-orbit records before storing](reports/0040-core-reject-invalid-binary-orbit-records.md) | [patch](patches/0040-core-reject-invalid-binary-orbit-records.patch) |
| 0041 | [Validate WDS records before accessing fields](reports/0041-core-validate-wds-records-before-access.md) | [patch](patches/0041-core-validate-wds-records-before-access.patch) |
| 0042 | [Validate GCVS records before accessing fields](reports/0042-core-validate-gcvs-records-before-access.md) | [patch](patches/0042-core-validate-gcvs-records-before-access.patch) |
| 0043 | [Validate DSO discovery records before field access](reports/0043-core-validate-dso-discovery-records.md) | [patch](patches/0043-core-validate-dso-discovery-records.patch) |
| 0044 | [Handle empty location roles before indexing](reports/0044-core-handle-empty-location-role.md) | [patch](patches/0044-core-handle-empty-location-role.patch) |
| 0045 | [Handle empty Exoplanets chart data](reports/0045-exoplanets-handle-empty-chart-data.md) | [patch](patches/0045-exoplanets-handle-empty-chart-data.patch) |
| 0046 | [Validate minor-planet discovery records](reports/0046-solar-system-editor-validate-discovery-records.md) | [patch](patches/0046-solar-system-editor-validate-discovery-records.patch) |
| 0047 | [Validate packed permanent minor-planet number length](reports/0047-solar-system-editor-validate-packed-number-length.md) | [patch](patches/0047-solar-system-editor-validate-packed-number-length.patch) |
| 0048 | [Preserve discoverer names in comet cross-reference records](reports/0048-solar-system-editor-preserve-comet-discoverer-field.md) | [patch](patches/0048-solar-system-editor-preserve-comet-discoverer-field.patch) |
| 0049 | [Reject invalid packed comet designations](reports/0049-solar-system-editor-reject-invalid-comet-designation.md) | [patch](patches/0049-solar-system-editor-reject-invalid-comet-designation.patch) |
| 0050 | [Handle incomplete Iridium TLE names](reports/0050-satellites-handle-incomplete-iridium-name.md) | [patch](patches/0050-satellites-handle-incomplete-iridium-name.patch) |
</details>

<details>
<summary>0051–0100</summary>

| ID | Report | Patch |
| --- | --- | --- |
| 0051 | [Reject meteor-shower records with no activity periods](reports/0051-meteor-showers-reject-empty-activity-list.md) | [patch](patches/0051-meteor-showers-reject-empty-activity-list.patch) |
| 0052 | [Validate DSO catalog records before conversion](reports/0052-nebula-catalog-validate-record-shape.md) | [patch](patches/0052-nebula-catalog-validate-record-shape.patch) |
| 0053 | [Reject incomplete spherical PATH contours](reports/0053-core-reject-incomplete-spherical-paths.md) | [patch](patches/0053-core-reject-incomplete-spherical-paths.patch) |
| 0054 | [Validate spherical region operator arguments](reports/0054-core-validate-spherical-region-arguments.md) | [patch](patches/0054-core-validate-spherical-region-arguments.patch) |
| 0055 | [Reject short serialized location lines](reports/0055-core-reject-short-location-lines.md) | [patch](patches/0055-core-reject-short-location-lines.patch) |
| 0056 | [Skip malformed ISO 639 language records](reports/0056-core-skip-malformed-iso-language-records.md) | [patch](patches/0056-core-skip-malformed-iso-language-records.patch) |
| 0057 | [Guard malformed anonymous comet names](reports/0057-solar-system-editor-guard-anonymous-comet-name.md) | [patch](patches/0057-solar-system-editor-guard-anonymous-comet-name.patch) |
| 0058 | [Validate old-style landscape configuration](reports/0058-core-validate-old-style-landscape-configuration.md) | [patch](patches/0058-core-validate-old-style-landscape-configuration.patch) |
| 0059 | [Ignore Enter on an empty text UI enum](reports/0059-tui-ignore-enter-for-empty-enum.md) | [patch](patches/0059-tui-ignore-enter-for-empty-enum.patch) |
| 0060 | [Validate the default satellite hint color](reports/0060-satellites-validate-default-hint-color.md) | [patch](patches/0060-satellites-validate-default-hint-color.patch) |
| 0061 | [Skip malformed satellite extra-data lines](reports/0061-satellites-skip-malformed-extra-data-lines.md) | [patch](patches/0061-satellites-skip-malformed-extra-data-lines.patch) |
| 0062 | [Validate HiPS image polygon coordinates](reports/0062-core-validate-sky-image-polygon-coordinates.md) | [patch](patches/0062-core-validate-sky-image-polygon-coordinates.patch) |
| 0063 | [Check RA and Dec conversions independently](reports/0063-core-check-ra-and-dec-conversions-independently.md) | [patch](patches/0063-core-check-ra-and-dec-conversions-independently.patch) |
| 0064 | [Check texture coordinate conversions independently](reports/0064-core-check-texture-coordinate-conversions-independently.md) | [patch](patches/0064-core-check-texture-coordinate-conversions-independently.patch) |
| 0065 | [Reject invalid serialized location coordinates](reports/0065-core-reject-invalid-location-coordinates.md) | [patch](patches/0065-core-reject-invalid-location-coordinates.patch) |
| 0066 | [Handle empty Mosaic Camera polygon-set files](reports/0066-mosaic-camera-handle-empty-polygon-set-files.md) | [patch](patches/0066-mosaic-camera-handle-empty-polygon-set-files.patch) |
| 0067 | [Preserve fractional TUI values when negating](reports/0067-tui-preserve-float-values-when-negating.md) | [patch](patches/0067-tui-preserve-float-values-when-negating.patch) |
| 0068 | [Validate coordinates in Remote Control location updates](reports/0068-remotectrl-validate-location-coordinates.md) | [patch](patches/0068-remotectrl-validate-location-coordinates.patch) |
| 0069 | [Reject non-finite FOV values in Remote Control](reports/0069-remotectrl-reject-nonfinite-fov.md) | [patch](patches/0069-remotectrl-reject-nonfinite-fov.patch) |
| 0070 | [Reject malformed GCVS field values](reports/0070-starmgr-reject-malformed-gcvs-values.md) | [patch](patches/0070-starmgr-reject-malformed-gcvs-values.patch) |
| 0071 | [Validate Remote Control nearby-search parameters](reports/0071-remotectrl-validate-nearby-search.md) | [patch](patches/0071-remotectrl-validate-nearby-search.patch) |
| 0072 | [Refine asymmetric lunar distance extrema](reports/0072-timenavigator-refine-asymmetric-moon-extrema.md) | [patch](patches/0072-timenavigator-refine-asymmetric-moon-extrema.patch) |
| 0073 | [Correct Earth perihelion and aphelion estimates](reports/0073-timenavigator-correct-earth-orbital-points.md) | [patch](patches/0073-timenavigator-correct-earth-orbital-points.patch) |
| 0074 | [Fix spherical cap and convex polygon intersection](reports/0074-core-fix-spherical-cap-polygon-intersection.md) | [patch](patches/0074-core-fix-spherical-cap-polygon-intersection.patch) |
| 0075 | [Guard spherical mirror tangent derivatives](reports/0075-core-guard-spherical-mirror-tangent-derivatives.md) | [patch](patches/0075-core-guard-spherical-mirror-tangent-derivatives.patch) |
| 0076 | [Bound sky-culture partition counts](reports/0076-core-bound-skyculture-partition-counts.md) | [patch](patches/0076-core-bound-skyculture-partition-counts.patch) |
| 0077 | [Reject invalid Nebula Textures centers](reports/0077-nebula-textures-reject-invalid-texture-centers.md) | [patch](patches/0077-nebula-textures-reject-invalid-texture-centers.patch) |
| 0078 | [Apply the HiPS tile-width default](reports/0078-core-default-hips-tile-width.md) | [patch](patches/0078-core-default-hips-tile-width.patch) |
| 0079 | [Respect the search length-sorting setting](reports/0079-search-respect-length-sorting-setting.md) | [patch](patches/0079-search-respect-length-sorting-setting.patch) |
| 0080 | [Scale movement durations once](reports/0080-core-scale-movement-duration-once.md) | [patch](patches/0080-core-scale-movement-duration-once.patch) |
| 0081 | [Honor object-selection removal](reports/0081-core-honor-object-selection-removal.md) | [patch](patches/0081-core-honor-object-selection-removal.patch) |
| 0082 | [Enforce the global object-search limit](reports/0082-core-enforce-global-object-search-limit.md) | [patch](patches/0082-core-enforce-global-object-search-limit.patch) |
| 0083 | [Count exact matches within the limit](reports/0083-core-count-exact-match-within-limit.md) | [patch](patches/0083-core-count-exact-match-within-limit.patch) |
| 0084 | [Prioritize case-insensitive exact matches](reports/0084-core-prioritize-case-insensitive-exact-matches.md) | [patch](patches/0084-core-prioritize-case-insensitive-exact-matches.patch) |
| 0085 | [Find exact search matches after the initial limit](reports/0085-core-find-exact-search-match-after-limit.md) | [patch](patches/0085-core-find-exact-search-match-after-limit.patch) |
| 0086 | [Handle empty Greek-name input](reports/0086-core-handle-empty-greek-name-input.md) | [patch](patches/0086-core-handle-empty-greek-name-input.patch) |
| 0087 | [Validate frame-rate settings](reports/0087-mainview-validate-frame-rate-settings.md) | [patch](patches/0087-mainview-validate-frame-rate-settings.patch) |
| 0088 | [Validate cursor-timeout values](reports/0088-mainview-validate-cursor-timeout.md) | [patch](patches/0088-mainview-validate-cursor-timeout.patch) |
| 0089 | [Validate screenshot DPI values](reports/0089-mainview-validate-screenshot-dpi.md) | [patch](patches/0089-mainview-validate-screenshot-dpi.patch) |
| 0090 | [Validate DSO size limits](reports/0090-nebula-validate-size-limits.md) | [patch](patches/0090-nebula-validate-size-limits.patch) |
| 0091 | [Validate DSO catalog numeric fields](reports/0091-nebula-validate-catalog-numeric-fields.md) | [patch](patches/0091-nebula-validate-catalog-numeric-fields.patch) |
| 0092 | [Reject non-finite binary-star orbital data](reports/0092-starmgr-reject-nonfinite-orbital-data.md) | [patch](patches/0092-starmgr-reject-nonfinite-orbital-data.patch) |
| 0093 | [Reject non-finite WDS measurements](reports/0093-starmgr-reject-nonfinite-wds-values.md) | [patch](patches/0093-starmgr-reject-nonfinite-wds-values.patch) |
| 0094 | [Check VTS time-command arguments before access](reports/0094-vts-check-time-command-arguments.md) | [patch](patches/0094-vts-check-time-command-arguments.patch) |
| 0095 | [Reject non-finite VTS time values](reports/0095-vts-reject-nonfinite-time-values.md) | [patch](patches/0095-vts-reject-nonfinite-time-values.patch) |
| 0096 | [Reject invalid location coordinate ranges](reports/0096-location-reject-invalid-coordinate-ranges.md) | [patch](patches/0096-location-reject-invalid-coordinate-ranges.patch) |
| 0097 | [Reject malformed DMS location input](reports/0097-location-reject-malformed-dms-input.md) | [patch](patches/0097-location-reject-malformed-dms-input.patch) |
| 0098 | [Reject out-of-range DMS components](reports/0098-location-reject-invalid-dms-components.md) | [patch](patches/0098-location-reject-invalid-dms-components.patch) |
| 0099 | [Reject trailing text in DMS conversion](reports/0099-core-reject-trailing-dms-text.md) | [patch](patches/0099-core-reject-trailing-dms-text.patch) |
| 0100 | [Reject non-finite spherical-region coordinates](reports/0100-core-reject-nonfinite-region-coordinates.md) | [patch](patches/0100-core-reject-nonfinite-region-coordinates.patch) |
</details>

<details>
<summary>0101–0150</summary>

| ID | Report | Patch |
| --- | --- | --- |
| 0101 | [Reject out-of-range declination](reports/0101-core-reject-out-of-range-declination.md) | [patch](patches/0101-core-reject-out-of-range-declination.patch) |
| 0102 | [Reject non-finite spherical-region angles](reports/0102-core-reject-nonfinite-region-angles.md) | [patch](patches/0102-core-reject-nonfinite-region-angles.patch) |
| 0103 | [Reject non-finite sky-image tile data](reports/0103-core-reject-nonfinite-sky-tile-data.md) | [patch](patches/0103-core-reject-nonfinite-sky-tile-data.patch) |
| 0104 | [Validate sky-image tile birth dates](reports/0104-core-validate-sky-tile-birth-jd.md) | [patch](patches/0104-core-validate-sky-tile-birth-jd.patch) |
| 0105 | [Reject invalid spherical-cap apertures](reports/0105-core-reject-invalid-spherical-cap-apertures.md) | [patch](patches/0105-core-reject-invalid-spherical-cap-apertures.patch) |
| 0106 | [Reject unknown spherical-region operators](reports/0106-core-reject-unknown-spherical-region-operators.md) | [patch](patches/0106-core-reject-unknown-spherical-region-operators.patch) |
| 0107 | [Reject non-finite region texture coordinates](reports/0107-core-reject-nonfinite-region-texture-coordinates.md) | [patch](patches/0107-core-reject-nonfinite-region-texture-coordinates.patch) |
| 0108 | [Reject unsupported region operators on Qt 6](reports/0108-core-reject-unsupported-region-operators-on-qt6.md) | [patch](patches/0108-core-reject-unsupported-region-operators-on-qt6.patch) |
| 0109 | [Report catalogue download errors](reports/0109-report-catalog-download-errors.md) | [patch](patches/0109-report-catalog-download-errors.patch) |
| 0110 | [Preserve catalogues on invalid downloads](reports/0110-preserve-catalogues-on-invalid-downloads.md) | [patch](patches/0110-preserve-catalogues-on-invalid-downloads.patch) |
| 0111 | [Reject empty downloaded catalogues](reports/0111-reject-empty-downloaded-catalogues.md) | [patch](patches/0111-reject-empty-downloaded-catalogues.patch) |
| 0112 | [Recover MPC import after empty downloads](reports/0112-recover-mpc-import-after-empty-download.md) | [patch](patches/0112-recover-mpc-import-after-empty-download.patch) |
| 0113 | [Recover MPC queries after empty results](reports/0113-recover-mpc-query-after-empty-results.md) | [patch](patches/0113-recover-mpc-query-after-empty-results.patch) |
| 0114 | [Limit MPC query redirects](reports/0114-limit-mpc-query-redirects.md) | [patch](patches/0114-limit-mpc-query-redirects.patch) |
| 0115 | [Reset MPC query timeout for each query](reports/0115-reset-mpc-query-timeout-for-each-query.md) | [patch](patches/0115-reset-mpc-query-timeout-for-each-query.patch) |
| 0116 | [Identify the ISS by catalog number](reports/0116-satellites-identify-iss-by-catalog-number.md) | [patch](patches/0116-satellites-identify-iss-by-catalog-number.patch) |
| 0117 | [Handle a zero quadratic distortion term](reports/0117-lens-distortion-handle-zero-quadratic-term.md) | [patch](patches/0117-lens-distortion-handle-zero-quadratic-term.patch) |
| 0118 | [Handle zero-constant quadratic roots](reports/0118-lens-distortion-handle-zero-constant-roots.md) | [patch](patches/0118-lens-distortion-handle-zero-constant-roots.patch) |
| 0119 | [Center the image rotation anchor on a pixel](reports/0119-lens-distortion-center-pixel-anchor.md) | [patch](patches/0119-lens-distortion-center-pixel-anchor.patch) |
| 0120 | [Handle the optical center in radial undistortion](reports/0120-lens-distortion-handle-optical-center.md) | [patch](patches/0120-lens-distortion-handle-optical-center.patch) |
| 0121 | [Reject invalid meteor shower ZHR activity](reports/0121-meteor-showers-reject-invalid-zhr-activity.md) | [patch](patches/0121-meteor-showers-reject-invalid-zhr-activity.patch) |
| 0122 | [Initialize the zenith up vector before the view direction](reports/0122-core-initialize-zenith-up-vector-first.md) | [patch](patches/0122-core-initialize-zenith-up-vector-first.patch) |
| 0123 | [Validate telescope field of view circles](reports/0123-telescope-control-validate-fov-circles.md) | [patch](patches/0123-telescope-control-validate-fov-circles.patch) |
| 0124 | [Validate MPC orbital dates](reports/0124-solar-system-editor-validate-mpc-dates.md) | [patch](patches/0124-solar-system-editor-validate-mpc-dates.patch) |
| 0125 | [Match MPC network replies to their request](reports/0125-solar-system-editor-match-network-replies.md) | [patch](patches/0125-solar-system-editor-match-network-replies.patch) |
| 0126 | [Preserve the fractional TLE epoch](reports/0126-satellites-preserve-tle-epoch-fraction.md) | [patch](patches/0126-satellites-preserve-tle-epoch-fraction.patch) |
| 0127 | [Correct the satellite Earth-shadow angle](reports/0127-satellites-correct-earth-shadow-angle.md) | [patch](patches/0127-satellites-correct-earth-shadow-angle.patch) |
| 0128 | [Reject incomplete satellite update files](reports/0128-satellites-reject-incomplete-update-files.md) | [patch](patches/0128-satellites-reject-incomplete-update-files.patch) |
| 0129 | [Select the newest TLE across sources](reports/0129-satellites-select-newest-tle-epoch.md) | [patch](patches/0129-satellites-select-newest-tle-epoch.patch) |
| 0130 | [Validate Remote Control direction vectors](reports/0130-remote-control-validate-json-directions.md) | [patch](patches/0130-remote-control-validate-json-directions.patch) |
| 0131 | [Reject out-of-range OBJ face indices](reports/0131-core-reject-out-of-range-obj-face-indices.md) | [patch](patches/0131-core-reject-out-of-range-obj-face-indices.patch) |
| 0132 | [Handle short line arrays in discontinuity checks](reports/0132-core-handle-short-line-arrays.md) | [patch](patches/0132-core-handle-short-line-arrays.patch) |
| 0133 | [Serialize empty polygon contours safely](reports/0133-core-serialize-empty-subcontours.md) | [patch](patches/0133-core-serialize-empty-subcontours.patch) |
| 0134 | [Reject malformed OBJ numeric tokens](reports/0134-core-reject-malformed-obj-numbers.md) | [patch](patches/0134-core-reject-malformed-obj-numbers.patch) |
| 0135 | [Reject invalid Scenery3D move coordinates](reports/0135-scenery3d-reject-invalid-move-coordinates.md) | [patch](patches/0135-scenery3d-reject-invalid-move-coordinates.patch) |
| 0136 | [Return zero area for an empty convex polygon](reports/0136-core-return-zero-area-for-empty-convex-polygon.md) | [patch](patches/0136-core-return-zero-area-for-empty-convex-polygon.patch) |
| 0137 | [Map exoplanet chart axes to the correct data](reports/0137-exoplanets-map-chart-axes-to-correct-data.md) | [patch](patches/0137-exoplanets-map-chart-axes-to-correct-data.patch) |
| 0138 | [Reject non-finite Remote Control time rates](reports/0138-remote-control-reject-nonfinite-timerate.md) | [patch](patches/0138-remote-control-reject-nonfinite-timerate.patch) |
| 0139 | [Reject invalid HTTP content lengths](reports/0139-remote-control-reject-invalid-content-length.md) | [patch](patches/0139-remote-control-reject-invalid-content-length.patch) |
| 0140 | [Handle HTTP header names case-insensitively](reports/0140-remote-control-handle-http-header-names-case-insensitively.md) | [patch](patches/0140-remote-control-handle-http-header-names-case-insensitively.patch) |
| 0141 | [Allow multipart bodies at the configured size limit](reports/0141-remote-control-allow-multipart-bodies-at-size-limit.md) | [patch](patches/0141-remote-control-allow-multipart-bodies-at-size-limit.patch) |
| 0142 | [Preserve plus signs in request paths](reports/0142-remote-control-preserve-plus-in-paths.md) | [patch](patches/0142-remote-control-preserve-plus-in-paths.patch) |
| 0143 | [Reject truncated percent escapes during URL decoding](reports/0143-remote-control-reject-truncated-percent-escapes.md) | [patch](patches/0143-remote-control-reject-truncated-percent-escapes.patch) |
| 0144 | [Reject invalid Mosaic Camera polygon coordinates](reports/0144-mosaic-camera-reject-invalid-polygon-coordinates.md) | [patch](patches/0144-mosaic-camera-reject-invalid-polygon-coordinates.patch) |
| 0145 | [Skip obsolete coordinate-based asterism lines](reports/0145-asterism-skip-legacy-coordinate-lines.md) | [patch](patches/0145-asterism-skip-legacy-coordinate-lines.patch) |
| 0146 | [Initialize Sky Culture Maker metadata enums](reports/0146-initialize-sky-culture-description-metadata.md) | [patch](patches/0146-initialize-sky-culture-description-metadata.patch) |
| 0147 | [Skip heightmap grids with degenerate horizontal extents](reports/0147-skip-heightmap-grid-with-degenerate-horizontal-extents.md) | [patch](patches/0147-skip-heightmap-grid-when-horizontal-range-is-degenerate.patch) |
| 0148 | [Reject OBJ files without faces](reports/0148-reject-obj-files-without-faces.md) | [patch](patches/0148-reject-obj-files-without-faces.patch) |
| 0149 | [Parse Scenery3D transform matrices atomically](reports/0149-parse-scenery3d-transform-matrices-atomically.md) | [patch](patches/0149-parse-scenery3d-transform-matrices-atomically.patch) |
| 0150 | [Validate Scenery3D camera clip planes](reports/0150-validate-scenery3d-camera-clip-planes.md) | [patch](patches/0150-validate-scenery3d-camera-clip-planes.patch) |
</details>

<details>
<summary>0151–0185</summary>

| ID | Report | Patch |
| --- | --- | --- |
| 0151 | [Guard short TLE designator lines](reports/0151-guard-short-tle-designator-lines.md) | [patch](patches/0151-guard-short-tle-designator-lines.patch) |
| 0152 | [Reject non-finite satellite colors](reports/0152-reject-nonfinite-satellite-colors.md) | [patch](patches/0152-reject-nonfinite-satellite-colors.patch) |
| 0153 | [Pad short TLE buffers](reports/0153-pad-short-tle-buffers.md) | [patch](patches/0153-pad-short-tle-buffers.patch) |
| 0154 | [Validate location population and altitude fields](reports/0154-validate-location-population-and-altitude.md) | [patch](patches/0154-validate-location-population-and-altitude.patch) |
| 0155 | [Validate IP geolocation coordinates](reports/0155-validate-ip-geolocation-coordinates.md) | [patch](patches/0155-validate-ip-geolocation-coordinates.patch) |
| 0156 | [Validate external GPS coordinates](reports/0156-validate-external-gps-coordinates.md) | [patch](patches/0156-validate-external-gps-coordinates.patch) |
| 0157 | [Validate external location altitudes](reports/0157-validate-external-location-altitudes.md) | [patch](patches/0157-validate-external-location-altitudes.patch) |
| 0158 | [Validate scripted observer locations](reports/0158-validate-script-observer-location.md) | [patch](patches/0158-validate-script-observer-location.patch) |
| 0159 | [Validate Astrometry WCS responses](reports/0159-validate-plate-solver-wcs.md) | [patch](patches/0159-validate-plate-solver-wcs.patch) |
| 0160 | [Reject invalid Alpaca telescope coordinates](reports/0160-reject-invalid-alpaca-coordinates.md) | [patch](patches/0160-reject-invalid-alpaca-coordinates.patch) |
| 0161 | [Reject invalid stored telescope points](reports/0161-reject-invalid-stored-telescope-points.md) | [patch](patches/0161-reject-invalid-stored-telescope-points.patch) |
| 0162 | [Prevent Exoplanet update interval overflow](reports/0162-prevent-exoplanet-update-interval-overflow.md) | [patch](patches/0162-prevent-exoplanet-update-interval-overflow.patch) |
| 0163 | [Prevent Novae update interval overflow](reports/0163-prevent-novae-update-interval-overflow.md) | [patch](patches/0163-prevent-novae-update-interval-overflow.patch) |
| 0164 | [Fix satellite and meteor shower update schedules](reports/0164-fix-satellite-and-meteor-shower-schedules.md) | [patch](patches/0164-fix-satellite-and-meteor-shower-schedules.patch) |
| 0165 | [Prevent catalog update frequency overflow](reports/0165-prevent-catalog-update-frequency-overflow.md) | [patch](patches/0165-prevent-catalog-update-frequency-overflow.patch) |
| 0166 | [Fix network cache size overflow](reports/0166-fix-network-cache-size-overflow.md) | [patch](patches/0166-fix-network-cache-size-overflow.patch) |
| 0167 | [Bound TOAST survey grid levels](reports/0167-bound-toast-survey-grid-level.md) | [patch](patches/0167-bound-toast-survey-grid-level.patch) |
| 0168 | [Validate custom screenshot dimensions](reports/0168-validate-custom-screenshot-dimensions.md) | [patch](patches/0168-validate-custom-screenshot-dimensions.patch) |
| 0169 | [Bound RemoteSync message payloads](reports/0169-bound-remote-sync-message-payloads.md) | [patch](patches/0169-bound-remote-sync-message-payloads.patch) |
| 0170 | [Parse tabs in OBJ files](reports/0170-parse-tabs-in-obj-files.md) | [patch](patches/0170-parse-tabs-in-obj-files.patch) |
| 0171 | [Join continued OBJ lines](reports/0171-join-continued-obj-lines.md) | [patch](patches/0171-join-continued-obj-lines.patch) |
| 0172 | [Preserve equals signs in HiPS properties](reports/0172-preserve-equals-in-hips-properties.md) | [patch](patches/0172-preserve-equals-in-hips-properties.patch) |
| 0173 | [Parse tabs in HiPS format lists](reports/0173-parse-tabs-in-hips-formats.md) | [patch](patches/0173-parse-tabs-in-hips-formats.patch) |
| 0174 | [Parse tab-separated HiPS status values](reports/0174-parse-tab-separated-hips-status.md) | [patch](patches/0174-parse-tab-separated-hips-status.patch) |
| 0175 | [Bound conjunction search results](reports/0175-bound-conjunction-search-results.md) | [patch](patches/0175-bound-conjunction-search-results.patch) |
| 0176 | [Reject invalid mount modes](reports/0176-reject-invalid-mount-modes.md) | [patch](patches/0176-reject-invalid-mount-modes.patch) |
| 0177 | [Reject invalid projection enum values](reports/0177-reject-invalid-projection-enums.md) | [patch](patches/0177-reject-invalid-projection-enums.patch) |
| 0178 | [Reject invalid DeltaT algorithm values](reports/0178-reject-invalid-delta-t-algorithms.md) | [patch](patches/0178-reject-invalid-delta-t-algorithms.patch) |
| 0179 | [Emit bounded astronomy factors](reports/0179-emit-bounded-astro-factors.md) | [patch](patches/0179-emit-bounded-astro-factors.patch) |
| 0180 | [Reject non-finite time rates](reports/0180-reject-nonfinite-time-rates.md) | [patch](patches/0180-reject-nonfinite-time-rates.patch) |
| 0181 | [Bound Julian Day setters](reports/0181-bound-julian-day-setters.md) | [patch](patches/0181-bound-julian-day-setters.patch) |
| 0182 | [Fix decimal-first double entry](reports/0182-fix-decimal-first-double-entry.md) | [patch](patches/0182-fix-decimal-first-double-entry.patch) |
| 0183 | [Keep TUI dates within supported range](reports/0183-keep-tui-date-within-supported-range.md) | [patch](patches/0183-keep-tui-date-within-supported-range.patch) |
| 0184 | [Use negative limits for unbounded orbit dates](reports/0184-use-negative-limits-for-unbounded-orbits.md) | [patch](patches/0184-use-negative-limits-for-unbounded-orbits.patch) |
| 0185 | [Correct negative chart extrema](reports/0185-correct-negative-chart-extrema.md) | [patch](patches/0185-correct-negative-chart-extrema.patch) |
</details>
