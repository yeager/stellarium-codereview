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

Each report describes the defect, the fix, and the available validation. Severity reflects the impact of the reported failure mode: **High** can terminate Stellarium, corrupt or lose data, or leave core state unusable; **Medium** causes incorrect results or disables a feature in a defined case; **Low** has limited presentation or usability impact. Expand a range to browse the reports.

<details>
<summary>0001–0050</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0001 | Medium | [Validate the navigation arrow scale](reports/0001-oculars-validate-arrow-scale.md) | [patch](patches/0001-oculars-validate-arrow-scale.patch) |
| 0002 | High | [Validate saved instrument indices](reports/0002-oculars-validate-saved-instrument-indices.md) | [patch](patches/0002-oculars-validate-saved-instrument-indices.patch) |
| 0003 | High | [Fix instrument navigation and eyepiece selection](reports/0003-oculars-safe-instrument-navigation.md) | [patch](patches/0003-oculars-safe-instrument-navigation.patch) |
| 0004 | Medium | [Guard rotation without a camera](reports/0004-oculars-guard-rotation-without-camera.md) | [patch](patches/0004-oculars-guard-rotation-without-camera.patch) |
| 0005 | High | [Handle panel updates without a telescope](reports/0005-oculars-panel-without-telescope.md) | [patch](patches/0005-oculars-panel-without-telescope.patch) |
| 0006 | Medium | [Preserve state on repeated CCD toggle requests](reports/0006-oculars-preserve-state-on-repeated-ccd-toggle.md) | [patch](patches/0006-oculars-preserve-state-on-repeated-ccd-toggle.patch) |
| 0007 | Medium | [Normalize rotations spanning multiple turns](reports/0007-oculars-normalize-multiple-turn-rotations.md) | [patch](patches/0007-oculars-normalize-multiple-turn-rotations.patch) |
| 0008 | Medium | [Preserve state on repeated eyepiece toggle requests](reports/0008-oculars-preserve-state-on-repeated-eyepiece-toggle.md) | [patch](patches/0008-oculars-preserve-state-on-repeated-eyepiece-toggle.patch) |
| 0009 | Medium | [Handle coincident circles with equal radii](reports/0009-core-handle-coincident-equal-circles.md) | [patch](patches/0009-core-handle-coincident-equal-circles.patch) |
| 0010 | Medium | [Compare numeric version segments](reports/0010-core-compare-numeric-version-segments.md) | [patch](patches/0010-core-compare-numeric-version-segments.patch) |
| 0011 | Medium | [Convert negative Julian days to valid clock times](reports/0011-core-normalize-negative-julian-time.md) | [patch](patches/0011-core-normalize-negative-julian-time.patch) |
| 0012 | Medium | [Normalize the month before rolling days](reports/0012-core-normalize-month-before-day-rollover.md) | [patch](patches/0012-core-normalize-month-before-day-rollover.patch) |
| 0013 | Medium | [Sort numeric prefixes before suffixes](reports/0013-core-sort-numeric-prefixes-before-suffixes.md) | [patch](patches/0013-core-sort-numeric-prefixes-before-suffixes.patch) |
| 0014 | Medium | [Compare numeric runs without integer conversion](reports/0014-core-compare-numeric-runs-without-integer-overflow.md) | [patch](patches/0014-core-compare-numeric-runs-without-integer-overflow.patch) |
| 0015 | Medium | [Preserve Qt's calendar when converting Julian days](reports/0015-core-preserve-qt-calendar-in-julian-day-conversion.md) | [patch](patches/0015-core-preserve-qt-calendar-in-julian-day-conversion.patch) |
| 0016 | Low | [Carry rounded seconds in adaptive hour labels](reports/0016-core-carry-rounded-adaptive-hour-labels.md) | [patch](patches/0016-core-carry-rounded-adaptive-hour-labels.patch) |
| 0017 | Low | [Preserve hundredths in adaptive degree labels](reports/0017-core-preserve-adaptive-degree-label-precision.md) | [patch](patches/0017-core-preserve-adaptive-degree-label-precision.patch) |
| 0018 | High | [Validate Pointer Coordinates custom positions](reports/0018-pointer-coordinates-validate-custom-position.md) | [patch](patches/0018-pointer-coordinates-validate-custom-position.patch) |
| 0019 | High | [Initialize Mosaic Camera visibility flags](reports/0019-mosaic-camera-initialize-visibility-flags.md) | [patch](patches/0019-mosaic-camera-initialize-visibility-flags.patch) |
| 0020 | Medium | [Handle empty Mosaic Camera lists](reports/0020-mosaic-camera-handle-empty-camera-lists.md) | [patch](patches/0020-mosaic-camera-handle-empty-camera-lists.patch) |
| 0021 | Medium | [Replace a stale saved Mosaic Camera selection](reports/0021-mosaic-camera-replace-stale-saved-selection.md) | [patch](patches/0021-mosaic-camera-replace-stale-saved-selection.patch) |
| 0022 | Medium | [Apply Mosaic Camera defaults immediately](reports/0022-mosaic-camera-apply-restored-settings-immediately.md) | [patch](patches/0022-mosaic-camera-apply-restored-settings-immediately.patch) |
| 0023 | Medium | [Preserve the selected camera when populating the dialog](reports/0023-mosaic-camera-preserve-selection-when-populating-dialog.md) | [patch](patches/0023-mosaic-camera-preserve-selection-when-populating-dialog.patch) |
| 0024 | High | [Guard dialog updates while replacing the camera list](reports/0024-mosaic-camera-guard-dialog-updates-during-list-replacement.md) | [patch](patches/0024-mosaic-camera-guard-dialog-updates-during-list-replacement.patch) |
| 0025 | Medium | [Refresh the camera dialog when shown](reports/0025-mosaic-camera-refresh-dialog-when-shown.md) | [patch](patches/0025-mosaic-camera-refresh-dialog-when-shown.patch) |
| 0026 | Low | [Trim coordinate input before parsing](reports/0026-core-trim-coordinate-input-before-parsing.md) | [patch](patches/0026-core-trim-coordinate-input-before-parsing.patch) |
| 0027 | Medium | [Refresh Time Navigator controls after restoring defaults](reports/0027-time-navigator-refresh-controls-after-restoring-defaults.md) | [patch](patches/0027-time-navigator-refresh-controls-after-restoring-defaults.patch) |
| 0028 | High | [Reject malformed object module identifiers](reports/0028-core-reject-malformed-object-module-ids.md) | [patch](patches/0028-core-reject-malformed-object-module-ids.patch) |
| 0029 | Medium | [Clamp the location distance cosine](reports/0029-core-clamp-location-angular-distance.md) | [patch](patches/0029-core-clamp-location-angular-distance.patch) |
| 0030 | Medium | [Return zero kilometers for identical coordinates](reports/0030-core-zero-distance-kilometers.md) | [patch](patches/0030-core-zero-distance-kilometers.patch) |
| 0031 | Medium | [Use haversine for nearby location distances](reports/0031-core-use-haversine-for-nearby-locations.md) | [patch](patches/0031-core-use-haversine-for-nearby-locations.patch) |
| 0032 | Medium | [Handle coincident zero-radius spherical caps](reports/0032-core-handle-coincident-point-caps.md) | [patch](patches/0032-core-handle-coincident-point-caps.patch) |
| 0033 | High | [Skip malformed country records](reports/0033-core-skip-malformed-country-records.md) | [patch](patches/0033-core-skip-malformed-country-records.patch) |
| 0034 | High | [Skip malformed region records](reports/0034-core-skip-malformed-region-records.md) | [patch](patches/0034-core-skip-malformed-region-records.patch) |
| 0035 | Medium | [Preserve the location list when saving fails](reports/0035-core-preserve-location-list-on-save-failure.md) | [patch](patches/0035-core-preserve-location-list-on-save-failure.patch) |
| 0036 | Medium | [Preserve the location list when deletion fails](reports/0036-core-preserve-location-list-on-delete-failure.md) | [patch](patches/0036-core-preserve-location-list-on-delete-failure.patch) |
| 0037 | Medium | [Recheck save eligibility after clearing a location name](reports/0037-gui-recheck-location-after-clearing-name.md) | [patch](patches/0037-gui-recheck-location-after-clearing-name.patch) |
| 0038 | Medium | [Reject invalid ISO date and time fields](reports/0038-core-reject-invalid-iso-dates.md) | [patch](patches/0038-core-reject-invalid-iso-dates.patch) |
| 0039 | Medium | [Use index counts for indexed vertex arrays](reports/0039-core-use-index-count-for-vertex-arrays.md) | [patch](patches/0039-core-use-index-count-for-vertex-arrays.patch) |
| 0040 | Medium | [Reject invalid binary-orbit records before storing](reports/0040-core-reject-invalid-binary-orbit-records.md) | [patch](patches/0040-core-reject-invalid-binary-orbit-records.patch) |
| 0041 | Medium | [Validate WDS records before accessing fields](reports/0041-core-validate-wds-records-before-access.md) | [patch](patches/0041-core-validate-wds-records-before-access.patch) |
| 0042 | High | [Validate GCVS records before accessing fields](reports/0042-core-validate-gcvs-records-before-access.md) | [patch](patches/0042-core-validate-gcvs-records-before-access.patch) |
| 0043 | High | [Validate DSO discovery records before field access](reports/0043-core-validate-dso-discovery-records.md) | [patch](patches/0043-core-validate-dso-discovery-records.patch) |
| 0044 | High | [Handle empty location roles before indexing](reports/0044-core-handle-empty-location-role.md) | [patch](patches/0044-core-handle-empty-location-role.patch) |
| 0045 | Medium | [Handle empty Exoplanets chart data](reports/0045-exoplanets-handle-empty-chart-data.md) | [patch](patches/0045-exoplanets-handle-empty-chart-data.patch) |
| 0046 | High | [Validate minor-planet discovery records](reports/0046-solar-system-editor-validate-discovery-records.md) | [patch](patches/0046-solar-system-editor-validate-discovery-records.patch) |
| 0047 | Medium | [Validate packed permanent minor-planet number length](reports/0047-solar-system-editor-validate-packed-number-length.md) | [patch](patches/0047-solar-system-editor-validate-packed-number-length.patch) |
| 0048 | Medium | [Preserve discoverer names in comet cross-reference records](reports/0048-solar-system-editor-preserve-comet-discoverer-field.md) | [patch](patches/0048-solar-system-editor-preserve-comet-discoverer-field.patch) |
| 0049 | High | [Reject invalid packed comet designations](reports/0049-solar-system-editor-reject-invalid-comet-designation.md) | [patch](patches/0049-solar-system-editor-reject-invalid-comet-designation.patch) |
| 0050 | High | [Handle incomplete Iridium TLE names](reports/0050-satellites-handle-incomplete-iridium-name.md) | [patch](patches/0050-satellites-handle-incomplete-iridium-name.patch) |
</details>

<details>
<summary>0051–0100</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0051 | High | [Reject meteor-shower records with no activity periods](reports/0051-meteor-showers-reject-empty-activity-list.md) | [patch](patches/0051-meteor-showers-reject-empty-activity-list.patch) |
| 0052 | High | [Validate DSO catalog records before conversion](reports/0052-nebula-catalog-validate-record-shape.md) | [patch](patches/0052-nebula-catalog-validate-record-shape.patch) |
| 0053 | Medium | [Reject incomplete spherical PATH contours](reports/0053-core-reject-incomplete-spherical-paths.md) | [patch](patches/0053-core-reject-incomplete-spherical-paths.patch) |
| 0054 | Medium | [Validate spherical region operator arguments](reports/0054-core-validate-spherical-region-arguments.md) | [patch](patches/0054-core-validate-spherical-region-arguments.patch) |
| 0055 | High | [Reject short serialized location lines](reports/0055-core-reject-short-location-lines.md) | [patch](patches/0055-core-reject-short-location-lines.patch) |
| 0056 | Medium | [Skip malformed ISO 639 language records](reports/0056-core-skip-malformed-iso-language-records.md) | [patch](patches/0056-core-skip-malformed-iso-language-records.patch) |
| 0057 | High | [Guard malformed anonymous comet names](reports/0057-solar-system-editor-guard-anonymous-comet-name.md) | [patch](patches/0057-solar-system-editor-guard-anonymous-comet-name.patch) |
| 0058 | High | [Validate old-style landscape configuration](reports/0058-core-validate-old-style-landscape-configuration.md) | [patch](patches/0058-core-validate-old-style-landscape-configuration.patch) |
| 0059 | Medium | [Ignore Enter on an empty text UI enum](reports/0059-tui-ignore-enter-for-empty-enum.md) | [patch](patches/0059-tui-ignore-enter-for-empty-enum.patch) |
| 0060 | High | [Validate the default satellite hint color](reports/0060-satellites-validate-default-hint-color.md) | [patch](patches/0060-satellites-validate-default-hint-color.patch) |
| 0061 | Medium | [Skip malformed satellite extra-data lines](reports/0061-satellites-skip-malformed-extra-data-lines.md) | [patch](patches/0061-satellites-skip-malformed-extra-data-lines.patch) |
| 0062 | Medium | [Validate HiPS image polygon coordinates](reports/0062-core-validate-sky-image-polygon-coordinates.md) | [patch](patches/0062-core-validate-sky-image-polygon-coordinates.patch) |
| 0063 | Medium | [Check RA and Dec conversions independently](reports/0063-core-check-ra-and-dec-conversions-independently.md) | [patch](patches/0063-core-check-ra-and-dec-conversions-independently.patch) |
| 0064 | Medium | [Check texture coordinate conversions independently](reports/0064-core-check-texture-coordinate-conversions-independently.md) | [patch](patches/0064-core-check-texture-coordinate-conversions-independently.patch) |
| 0065 | Medium | [Reject invalid serialized location coordinates](reports/0065-core-reject-invalid-location-coordinates.md) | [patch](patches/0065-core-reject-invalid-location-coordinates.patch) |
| 0066 | High | [Handle empty Mosaic Camera polygon-set files](reports/0066-mosaic-camera-handle-empty-polygon-set-files.md) | [patch](patches/0066-mosaic-camera-handle-empty-polygon-set-files.patch) |
| 0067 | Medium | [Preserve fractional TUI values when negating](reports/0067-tui-preserve-float-values-when-negating.md) | [patch](patches/0067-tui-preserve-float-values-when-negating.patch) |
| 0068 | Medium | [Validate coordinates in Remote Control location updates](reports/0068-remotectrl-validate-location-coordinates.md) | [patch](patches/0068-remotectrl-validate-location-coordinates.patch) |
| 0069 | Medium | [Reject non-finite FOV values in Remote Control](reports/0069-remotectrl-reject-nonfinite-fov.md) | [patch](patches/0069-remotectrl-reject-nonfinite-fov.patch) |
| 0070 | Medium | [Reject malformed GCVS field values](reports/0070-starmgr-reject-malformed-gcvs-values.md) | [patch](patches/0070-starmgr-reject-malformed-gcvs-values.patch) |
| 0071 | Medium | [Validate Remote Control nearby-search parameters](reports/0071-remotectrl-validate-nearby-search.md) | [patch](patches/0071-remotectrl-validate-nearby-search.patch) |
| 0072 | Medium | [Refine asymmetric lunar distance extrema](reports/0072-timenavigator-refine-asymmetric-moon-extrema.md) | [patch](patches/0072-timenavigator-refine-asymmetric-moon-extrema.patch) |
| 0073 | Medium | [Correct Earth perihelion and aphelion estimates](reports/0073-timenavigator-correct-earth-orbital-points.md) | [patch](patches/0073-timenavigator-correct-earth-orbital-points.patch) |
| 0074 | Medium | [Fix spherical cap and convex polygon intersection](reports/0074-core-fix-spherical-cap-polygon-intersection.md) | [patch](patches/0074-core-fix-spherical-cap-polygon-intersection.patch) |
| 0075 | Medium | [Guard spherical mirror tangent derivatives](reports/0075-core-guard-spherical-mirror-tangent-derivatives.md) | [patch](patches/0075-core-guard-spherical-mirror-tangent-derivatives.patch) |
| 0076 | High | [Bound sky-culture partition counts](reports/0076-core-bound-skyculture-partition-counts.md) | [patch](patches/0076-core-bound-skyculture-partition-counts.patch) |
| 0077 | Medium | [Reject invalid Nebula Textures centers](reports/0077-nebula-textures-reject-invalid-texture-centers.md) | [patch](patches/0077-nebula-textures-reject-invalid-texture-centers.patch) |
| 0078 | Medium | [Apply the HiPS tile-width default](reports/0078-core-default-hips-tile-width.md) | [patch](patches/0078-core-default-hips-tile-width.patch) |
| 0079 | Low | [Respect the search length-sorting setting](reports/0079-search-respect-length-sorting-setting.md) | [patch](patches/0079-search-respect-length-sorting-setting.patch) |
| 0080 | Medium | [Scale movement durations once](reports/0080-core-scale-movement-duration-once.md) | [patch](patches/0080-core-scale-movement-duration-once.patch) |
| 0081 | Medium | [Honor object-selection removal](reports/0081-core-honor-object-selection-removal.md) | [patch](patches/0081-core-honor-object-selection-removal.patch) |
| 0082 | Medium | [Enforce the global object-search limit](reports/0082-core-enforce-global-object-search-limit.md) | [patch](patches/0082-core-enforce-global-object-search-limit.patch) |
| 0083 | Medium | [Count exact matches within the limit](reports/0083-core-count-exact-match-within-limit.md) | [patch](patches/0083-core-count-exact-match-within-limit.patch) |
| 0084 | Low | [Prioritize case-insensitive exact matches](reports/0084-core-prioritize-case-insensitive-exact-matches.md) | [patch](patches/0084-core-prioritize-case-insensitive-exact-matches.patch) |
| 0085 | Medium | [Find exact search matches after the initial limit](reports/0085-core-find-exact-search-match-after-limit.md) | [patch](patches/0085-core-find-exact-search-match-after-limit.patch) |
| 0086 | High | [Handle empty Greek-name input](reports/0086-core-handle-empty-greek-name-input.md) | [patch](patches/0086-core-handle-empty-greek-name-input.patch) |
| 0087 | Medium | [Validate frame-rate settings](reports/0087-mainview-validate-frame-rate-settings.md) | [patch](patches/0087-mainview-validate-frame-rate-settings.patch) |
| 0088 | Medium | [Validate cursor-timeout values](reports/0088-mainview-validate-cursor-timeout.md) | [patch](patches/0088-mainview-validate-cursor-timeout.patch) |
| 0089 | Medium | [Validate screenshot DPI values](reports/0089-mainview-validate-screenshot-dpi.md) | [patch](patches/0089-mainview-validate-screenshot-dpi.patch) |
| 0090 | Medium | [Validate DSO size limits](reports/0090-nebula-validate-size-limits.md) | [patch](patches/0090-nebula-validate-size-limits.patch) |
| 0091 | Medium | [Validate DSO catalog numeric fields](reports/0091-nebula-validate-catalog-numeric-fields.md) | [patch](patches/0091-nebula-validate-catalog-numeric-fields.patch) |
| 0092 | Medium | [Reject non-finite binary-star orbital data](reports/0092-starmgr-reject-nonfinite-orbital-data.md) | [patch](patches/0092-starmgr-reject-nonfinite-orbital-data.patch) |
| 0093 | Medium | [Reject non-finite WDS measurements](reports/0093-starmgr-reject-nonfinite-wds-values.md) | [patch](patches/0093-starmgr-reject-nonfinite-wds-values.patch) |
| 0094 | Medium | [Check VTS time-command arguments before access](reports/0094-vts-check-time-command-arguments.md) | [patch](patches/0094-vts-check-time-command-arguments.patch) |
| 0095 | Medium | [Reject non-finite VTS time values](reports/0095-vts-reject-nonfinite-time-values.md) | [patch](patches/0095-vts-reject-nonfinite-time-values.patch) |
| 0096 | Medium | [Reject invalid location coordinate ranges](reports/0096-location-reject-invalid-coordinate-ranges.md) | [patch](patches/0096-location-reject-invalid-coordinate-ranges.patch) |
| 0097 | Medium | [Reject malformed DMS location input](reports/0097-location-reject-malformed-dms-input.md) | [patch](patches/0097-location-reject-malformed-dms-input.patch) |
| 0098 | Medium | [Reject out-of-range DMS components](reports/0098-location-reject-invalid-dms-components.md) | [patch](patches/0098-location-reject-invalid-dms-components.patch) |
| 0099 | Medium | [Reject trailing text in DMS conversion](reports/0099-core-reject-trailing-dms-text.md) | [patch](patches/0099-core-reject-trailing-dms-text.patch) |
| 0100 | Medium | [Reject non-finite spherical-region coordinates](reports/0100-core-reject-nonfinite-region-coordinates.md) | [patch](patches/0100-core-reject-nonfinite-region-coordinates.patch) |
</details>

<details>
<summary>0101–0150</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0101 | Medium | [Reject out-of-range declination](reports/0101-core-reject-out-of-range-declination.md) | [patch](patches/0101-core-reject-out-of-range-declination.patch) |
| 0102 | High | [Reject non-finite spherical-region angles](reports/0102-core-reject-nonfinite-region-angles.md) | [patch](patches/0102-core-reject-nonfinite-region-angles.patch) |
| 0103 | Medium | [Reject non-finite sky-image tile data](reports/0103-core-reject-nonfinite-sky-tile-data.md) | [patch](patches/0103-core-reject-nonfinite-sky-tile-data.patch) |
| 0104 | Medium | [Validate sky-image tile birth dates](reports/0104-core-validate-sky-tile-birth-jd.md) | [patch](patches/0104-core-validate-sky-tile-birth-jd.patch) |
| 0105 | Medium | [Reject invalid spherical-cap apertures](reports/0105-core-reject-invalid-spherical-cap-apertures.md) | [patch](patches/0105-core-reject-invalid-spherical-cap-apertures.patch) |
| 0106 | Medium | [Reject unknown spherical-region operators](reports/0106-core-reject-unknown-spherical-region-operators.md) | [patch](patches/0106-core-reject-unknown-spherical-region-operators.patch) |
| 0107 | Medium | [Reject non-finite region texture coordinates](reports/0107-core-reject-nonfinite-region-texture-coordinates.md) | [patch](patches/0107-core-reject-nonfinite-region-texture-coordinates.patch) |
| 0108 | Medium | [Reject unsupported region operators on Qt 6](reports/0108-core-reject-unsupported-region-operators-on-qt6.md) | [patch](patches/0108-core-reject-unsupported-region-operators-on-qt6.patch) |
| 0109 | Medium | [Report catalogue download errors](reports/0109-report-catalog-download-errors.md) | [patch](patches/0109-report-catalog-download-errors.patch) |
| 0110 | Medium | [Preserve catalogues on invalid downloads](reports/0110-preserve-catalogues-on-invalid-downloads.md) | [patch](patches/0110-preserve-catalogues-on-invalid-downloads.patch) |
| 0111 | Medium | [Reject empty downloaded catalogues](reports/0111-reject-empty-downloaded-catalogues.md) | [patch](patches/0111-reject-empty-downloaded-catalogues.patch) |
| 0112 | Medium | [Recover MPC import after empty downloads](reports/0112-recover-mpc-import-after-empty-download.md) | [patch](patches/0112-recover-mpc-import-after-empty-download.patch) |
| 0113 | Medium | [Recover MPC queries after empty results](reports/0113-recover-mpc-query-after-empty-results.md) | [patch](patches/0113-recover-mpc-query-after-empty-results.patch) |
| 0114 | Medium | [Limit MPC query redirects](reports/0114-limit-mpc-query-redirects.md) | [patch](patches/0114-limit-mpc-query-redirects.patch) |
| 0115 | Medium | [Reset MPC query timeout for each query](reports/0115-reset-mpc-query-timeout-for-each-query.md) | [patch](patches/0115-reset-mpc-query-timeout-for-each-query.patch) |
| 0116 | Medium | [Identify the ISS by catalog number](reports/0116-satellites-identify-iss-by-catalog-number.md) | [patch](patches/0116-satellites-identify-iss-by-catalog-number.patch) |
| 0117 | Medium | [Handle a zero quadratic distortion term](reports/0117-lens-distortion-handle-zero-quadratic-term.md) | [patch](patches/0117-lens-distortion-handle-zero-quadratic-term.patch) |
| 0118 | Medium | [Handle zero-constant quadratic roots](reports/0118-lens-distortion-handle-zero-constant-roots.md) | [patch](patches/0118-lens-distortion-handle-zero-constant-roots.patch) |
| 0119 | Low | [Center the image rotation anchor on a pixel](reports/0119-lens-distortion-center-pixel-anchor.md) | [patch](patches/0119-lens-distortion-center-pixel-anchor.patch) |
| 0120 | Medium | [Handle the optical center in radial undistortion](reports/0120-lens-distortion-handle-optical-center.md) | [patch](patches/0120-lens-distortion-handle-optical-center.patch) |
| 0121 | High | [Reject invalid meteor shower ZHR activity](reports/0121-meteor-showers-reject-invalid-zhr-activity.md) | [patch](patches/0121-meteor-showers-reject-invalid-zhr-activity.patch) |
| 0122 | High | [Initialize the zenith up vector before the view direction](reports/0122-core-initialize-zenith-up-vector-first.md) | [patch](patches/0122-core-initialize-zenith-up-vector-first.patch) |
| 0123 | Medium | [Validate telescope field of view circles](reports/0123-telescope-control-validate-fov-circles.md) | [patch](patches/0123-telescope-control-validate-fov-circles.patch) |
| 0124 | Medium | [Validate MPC orbital dates](reports/0124-solar-system-editor-validate-mpc-dates.md) | [patch](patches/0124-solar-system-editor-validate-mpc-dates.patch) |
| 0125 | Medium | [Match MPC network replies to their request](reports/0125-solar-system-editor-match-network-replies.md) | [patch](patches/0125-solar-system-editor-match-network-replies.patch) |
| 0126 | Medium | [Preserve the fractional TLE epoch](reports/0126-satellites-preserve-tle-epoch-fraction.md) | [patch](patches/0126-satellites-preserve-tle-epoch-fraction.patch) |
| 0127 | Medium | [Correct the satellite Earth-shadow angle](reports/0127-satellites-correct-earth-shadow-angle.md) | [patch](patches/0127-satellites-correct-earth-shadow-angle.patch) |
| 0128 | Medium | [Reject incomplete satellite update files](reports/0128-satellites-reject-incomplete-update-files.md) | [patch](patches/0128-satellites-reject-incomplete-update-files.patch) |
| 0129 | Medium | [Select the newest TLE across sources](reports/0129-satellites-select-newest-tle-epoch.md) | [patch](patches/0129-satellites-select-newest-tle-epoch.patch) |
| 0130 | Medium | [Validate Remote Control direction vectors](reports/0130-remote-control-validate-json-directions.md) | [patch](patches/0130-remote-control-validate-json-directions.patch) |
| 0131 | Medium | [Reject out-of-range OBJ face indices](reports/0131-core-reject-out-of-range-obj-face-indices.md) | [patch](patches/0131-core-reject-out-of-range-obj-face-indices.patch) |
| 0132 | Medium | [Handle short line arrays in discontinuity checks](reports/0132-core-handle-short-line-arrays.md) | [patch](patches/0132-core-handle-short-line-arrays.patch) |
| 0133 | Medium | [Serialize empty polygon contours safely](reports/0133-core-serialize-empty-subcontours.md) | [patch](patches/0133-core-serialize-empty-subcontours.patch) |
| 0134 | High | [Reject malformed OBJ numeric tokens](reports/0134-core-reject-malformed-obj-numbers.md) | [patch](patches/0134-core-reject-malformed-obj-numbers.patch) |
| 0135 | Medium | [Reject invalid Scenery3D move coordinates](reports/0135-scenery3d-reject-invalid-move-coordinates.md) | [patch](patches/0135-scenery3d-reject-invalid-move-coordinates.patch) |
| 0136 | Medium | [Return zero area for an empty convex polygon](reports/0136-core-return-zero-area-for-empty-convex-polygon.md) | [patch](patches/0136-core-return-zero-area-for-empty-convex-polygon.patch) |
| 0137 | Medium | [Map exoplanet chart axes to the correct data](reports/0137-exoplanets-map-chart-axes-to-correct-data.md) | [patch](patches/0137-exoplanets-map-chart-axes-to-correct-data.patch) |
| 0138 | Medium | [Reject non-finite Remote Control time rates](reports/0138-remote-control-reject-nonfinite-timerate.md) | [patch](patches/0138-remote-control-reject-nonfinite-timerate.patch) |
| 0139 | Medium | [Reject invalid HTTP content lengths](reports/0139-remote-control-reject-invalid-content-length.md) | [patch](patches/0139-remote-control-reject-invalid-content-length.patch) |
| 0140 | Medium | [Handle HTTP header names case-insensitively](reports/0140-remote-control-handle-http-header-names-case-insensitively.md) | [patch](patches/0140-remote-control-handle-http-header-names-case-insensitively.patch) |
| 0141 | Medium | [Allow multipart bodies at the configured size limit](reports/0141-remote-control-allow-multipart-bodies-at-size-limit.md) | [patch](patches/0141-remote-control-allow-multipart-bodies-at-size-limit.patch) |
| 0142 | Medium | [Preserve plus signs in request paths](reports/0142-remote-control-preserve-plus-in-paths.md) | [patch](patches/0142-remote-control-preserve-plus-in-paths.patch) |
| 0143 | Medium | [Reject truncated percent escapes during URL decoding](reports/0143-remote-control-reject-truncated-percent-escapes.md) | [patch](patches/0143-remote-control-reject-truncated-percent-escapes.patch) |
| 0144 | Medium | [Reject invalid Mosaic Camera polygon coordinates](reports/0144-mosaic-camera-reject-invalid-polygon-coordinates.md) | [patch](patches/0144-mosaic-camera-reject-invalid-polygon-coordinates.patch) |
| 0145 | High | [Skip obsolete coordinate-based asterism lines](reports/0145-asterism-skip-legacy-coordinate-lines.md) | [patch](patches/0145-asterism-skip-legacy-coordinate-lines.patch) |
| 0146 | High | [Initialize Sky Culture Maker metadata enums](reports/0146-initialize-sky-culture-description-metadata.md) | [patch](patches/0146-initialize-sky-culture-description-metadata.patch) |
| 0147 | Medium | [Skip heightmap grids with degenerate horizontal extents](reports/0147-skip-heightmap-grid-with-degenerate-horizontal-extents.md) | [patch](patches/0147-skip-heightmap-grid-when-horizontal-range-is-degenerate.patch) |
| 0148 | Medium | [Reject OBJ files without faces](reports/0148-reject-obj-files-without-faces.md) | [patch](patches/0148-reject-obj-files-without-faces.patch) |
| 0149 | Medium | [Parse Scenery3D transform matrices atomically](reports/0149-parse-scenery3d-transform-matrices-atomically.md) | [patch](patches/0149-parse-scenery3d-transform-matrices-atomically.patch) |
| 0150 | Medium | [Validate Scenery3D camera clip planes](reports/0150-validate-scenery3d-camera-clip-planes.md) | [patch](patches/0150-validate-scenery3d-camera-clip-planes.patch) |
</details>

<details>
<summary>0151–0200</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0151 | Medium | [Guard short TLE designator lines](reports/0151-guard-short-tle-designator-lines.md) | [patch](patches/0151-guard-short-tle-designator-lines.patch) |
| 0152 | Medium | [Reject non-finite satellite colors](reports/0152-reject-nonfinite-satellite-colors.md) | [patch](patches/0152-reject-nonfinite-satellite-colors.patch) |
| 0153 | Medium | [Pad short TLE buffers](reports/0153-pad-short-tle-buffers.md) | [patch](patches/0153-pad-short-tle-buffers.patch) |
| 0154 | High | [Validate location population and altitude fields](reports/0154-validate-location-population-and-altitude.md) | [patch](patches/0154-validate-location-population-and-altitude.patch) |
| 0155 | Medium | [Validate IP geolocation coordinates](reports/0155-validate-ip-geolocation-coordinates.md) | [patch](patches/0155-validate-ip-geolocation-coordinates.patch) |
| 0156 | Medium | [Validate external GPS coordinates](reports/0156-validate-external-gps-coordinates.md) | [patch](patches/0156-validate-external-gps-coordinates.patch) |
| 0157 | Medium | [Validate external location altitudes](reports/0157-validate-external-location-altitudes.md) | [patch](patches/0157-validate-external-location-altitudes.patch) |
| 0158 | Medium | [Validate scripted observer locations](reports/0158-validate-script-observer-location.md) | [patch](patches/0158-validate-script-observer-location.patch) |
| 0159 | High | [Validate Astrometry WCS responses](reports/0159-validate-plate-solver-wcs.md) | [patch](patches/0159-validate-plate-solver-wcs.patch) |
| 0160 | Medium | [Reject invalid Alpaca telescope coordinates](reports/0160-reject-invalid-alpaca-coordinates.md) | [patch](patches/0160-reject-invalid-alpaca-coordinates.patch) |
| 0161 | Medium | [Reject invalid stored telescope points](reports/0161-reject-invalid-stored-telescope-points.md) | [patch](patches/0161-reject-invalid-stored-telescope-points.patch) |
| 0162 | Medium | [Prevent Exoplanet update interval overflow](reports/0162-prevent-exoplanet-update-interval-overflow.md) | [patch](patches/0162-prevent-exoplanet-update-interval-overflow.patch) |
| 0163 | Medium | [Prevent Novae update interval overflow](reports/0163-prevent-novae-update-interval-overflow.md) | [patch](patches/0163-prevent-novae-update-interval-overflow.patch) |
| 0164 | Medium | [Fix satellite and meteor shower update schedules](reports/0164-fix-satellite-and-meteor-shower-schedules.md) | [patch](patches/0164-fix-satellite-and-meteor-shower-schedules.patch) |
| 0165 | Medium | [Prevent catalog update frequency overflow](reports/0165-prevent-catalog-update-frequency-overflow.md) | [patch](patches/0165-prevent-catalog-update-frequency-overflow.patch) |
| 0166 | Medium | [Fix network cache size overflow](reports/0166-fix-network-cache-size-overflow.md) | [patch](patches/0166-fix-network-cache-size-overflow.patch) |
| 0167 | Medium | [Bound TOAST survey grid levels](reports/0167-bound-toast-survey-grid-level.md) | [patch](patches/0167-bound-toast-survey-grid-level.patch) |
| 0168 | Medium | [Validate custom screenshot dimensions](reports/0168-validate-custom-screenshot-dimensions.md) | [patch](patches/0168-validate-custom-screenshot-dimensions.patch) |
| 0169 | Medium | [Bound RemoteSync message payloads](reports/0169-bound-remote-sync-message-payloads.md) | [patch](patches/0169-bound-remote-sync-message-payloads.patch) |
| 0170 | Medium | [Parse tabs in OBJ files](reports/0170-parse-tabs-in-obj-files.md) | [patch](patches/0170-parse-tabs-in-obj-files.patch) |
| 0171 | Medium | [Join continued OBJ lines](reports/0171-join-continued-obj-lines.md) | [patch](patches/0171-join-continued-obj-lines.patch) |
| 0172 | Medium | [Preserve equals signs in HiPS properties](reports/0172-preserve-equals-in-hips-properties.md) | [patch](patches/0172-preserve-equals-in-hips-properties.patch) |
| 0173 | Medium | [Parse tabs in HiPS format lists](reports/0173-parse-tabs-in-hips-formats.md) | [patch](patches/0173-parse-tabs-in-hips-formats.patch) |
| 0174 | Medium | [Parse tab-separated HiPS status values](reports/0174-parse-tab-separated-hips-status.md) | [patch](patches/0174-parse-tab-separated-hips-status.patch) |
| 0175 | Medium | [Bound conjunction search results](reports/0175-bound-conjunction-search-results.md) | [patch](patches/0175-bound-conjunction-search-results.patch) |
| 0176 | Medium | [Reject invalid mount modes](reports/0176-reject-invalid-mount-modes.md) | [patch](patches/0176-reject-invalid-mount-modes.patch) |
| 0177 | Medium | [Reject invalid projection enum values](reports/0177-reject-invalid-projection-enums.md) | [patch](patches/0177-reject-invalid-projection-enums.patch) |
| 0178 | Medium | [Reject invalid DeltaT algorithm values](reports/0178-reject-invalid-delta-t-algorithms.md) | [patch](patches/0178-reject-invalid-delta-t-algorithms.patch) |
| 0179 | Medium | [Emit bounded astronomy factors](reports/0179-emit-bounded-astro-factors.md) | [patch](patches/0179-emit-bounded-astro-factors.patch) |
| 0180 | Medium | [Reject non-finite time rates](reports/0180-reject-nonfinite-time-rates.md) | [patch](patches/0180-reject-nonfinite-time-rates.patch) |
| 0181 | Medium | [Bound Julian Day setters](reports/0181-bound-julian-day-setters.md) | [patch](patches/0181-bound-julian-day-setters.patch) |
| 0182 | Low | [Fix decimal-first double entry](reports/0182-fix-decimal-first-double-entry.md) | [patch](patches/0182-fix-decimal-first-double-entry.patch) |
| 0183 | Medium | [Keep TUI dates within supported range](reports/0183-keep-tui-date-within-supported-range.md) | [patch](patches/0183-keep-tui-date-within-supported-range.patch) |
| 0184 | Medium | [Use negative limits for unbounded orbit dates](reports/0184-use-negative-limits-for-unbounded-orbits.md) | [patch](patches/0184-use-negative-limits-for-unbounded-orbits.patch) |
| 0185 | Medium | [Correct negative chart extrema](reports/0185-correct-negative-chart-extrema.md) | [patch](patches/0185-correct-negative-chart-extrema.patch) |
| 0186 | Medium | [Skip AngleMeasure endpoints without a valid projection](reports/0186-angle-measure-ignore-invalid-endpoints.md) | [patch](patches/0186-angle-measure-ignore-invalid-endpoints.patch) |
| 0187 | Medium | [Reject invalid tone-mapping parameters](reports/0187-reject-invalid-tonemapping-parameters.md) | [patch](patches/0187-reject-invalid-tonemapping-parameters.patch) |
| 0188 | Medium | [Validate dynamic Moon scale FOV limits](reports/0188-validate-dynamic-moon-fov-range.md) | [patch](patches/0188-validate-dynamic-moon-fov-range.patch) |
| 0189 | Medium | [Validate Solar System display scales](reports/0189-validate-solar-system-display-scales.md) | [patch](patches/0189-validate-solar-system-display-scales.patch) |
| 0190 | Medium | [Validate spherical mirror radii](reports/0190-validate-spherical-mirror-radii.md) | [patch](patches/0190-validate-spherical-mirror-radii.patch) |
| 0191 | Medium | [Triangulate concave OBJ faces](reports/0191-triangulate-concave-obj-faces.md) | [patch](patches/0191-triangulate-concave-obj-faces.patch) |
| 0192 | Low | [Serialize server credits correctly](reports/0192-serialize-server-credits-correctly.md) | [patch](patches/0192-serialize-server-credits-correctly.patch) |
| 0193 | Low | [Separate OctahedronPolygon JSON values](reports/0193-separate-octahedron-json-values.md) | [patch](patches/0193-separate-octahedron-json-values.patch) |
| 0194 | Medium | [Serialize sky image tile polygons](reports/0194-serialize-sky-image-tile-polygons.md) | [patch](patches/0194-serialize-sky-image-tile-polygons.patch) |
| 0195 | Medium | [Round-trip convex polygon JSON](reports/0195-round-trip-convex-polygon-json.md) | [patch](patches/0195-round-trip-convex-polygon-json.patch) |
| 0196 | Medium | [Round-trip spherical point JSON](reports/0196-round-trip-spherical-point-json.md) | [patch](patches/0196-round-trip-spherical-point-json.patch) |
| 0197 | Medium | [Load spherical region JSON arrays](reports/0197-load-spherical-region-json-arrays.md) | [patch](patches/0197-load-spherical-region-json-arrays.patch) |
| 0198 | Medium | [Preserve HiPS release time in cache versions](reports/0198-keep-minute-hiPS-release-cache-version.md) | [patch](patches/0198-keep-minute-hiPS-release-cache-version.patch) |
| 0199 | Medium | [Fall back to standard UTM zones outside special bands](reports/0199-fallback-to-standard-utm-zones-outside-special-bands.md) | [patch](patches/0199-fallback-to-standard-utm-zones-outside-special-bands.patch) |
| 0200 | Low | [Validate Remote Control window dimensions](reports/0200-reject-invalid-remote-window-dimensions.md) | [patch](patches/0200-reject-invalid-remote-window-dimensions.patch) |
</details>

<details>
<summary>0201–0250</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0201 | Medium | [Reject non-finite Remote Control movement values](reports/0201-reject-nonfinite-remote-movement-values.md) | [patch](patches/0201-reject-nonfinite-remote-movement-values.patch) |
| 0202 | Low | [Reject non-finite satellite extra data](reports/0202-reject-nonfinite-satellite-extra-data.md) | [patch](patches/0202-reject-nonfinite-satellite-extra-data.patch) |
| 0203 | Medium | [Include nearby Time Navigator events](reports/0203-include-nearby-time-navigator-events.md) | [patch](patches/0203-include-nearby-time-navigator-events.patch) |
| 0204 | Medium | [Handle meteor shower activity across solar longitude zero](reports/0204-handle-meteor-shower-longitude-wrap.md) | [patch](patches/0204-handle-meteor-shower-longitude-wrap.patch) |
| 0205 | Low | [Include heightmap maximum boundaries](reports/0205-include-heightmap-maximum-boundaries.md) | [patch](patches/0205-include-heightmap-maximum-boundaries.patch) |
| 0206 | Low | [Fix malformed meteor-shower help HTML](reports/0206-fix-meteor-shower-help-html.md) | [patch](patches/0206-fix-meteor-shower-help-html.patch) |
| 0207 | Low | [Reject invalid aircraft coordinates](reports/0207-reject-invalid-aircraft-coordinates.md) | [patch](patches/0207-reject-invalid-aircraft-coordinates.patch) |
| 0208 | Low | [Round-trip quoted LensDistortionEstimator CSV fields](reports/0208-round-trip-lens-distortion-csv-fields.md) | [patch](patches/0208-round-trip-lens-distortion-csv-fields.patch) |
| 0209 | Medium | [Check all polygons when resolving nebula texture conflicts](reports/0209-check-all-nebula-texture-polygons.md) | [patch](patches/0209-check-all-nebula-texture-polygons.patch) |
| 0210 | Medium | [Save nebula texture configuration atomically](reports/0210-save-nebula-texture-config-atomically.md) | [patch](patches/0210-save-nebula-texture-config-atomically.patch) |
| 0211 | Medium | [Default invalid RemoteSync reconnect intervals](reports/0211-default-invalid-remotesync-reconnect-interval.md) | [patch](patches/0211-default-invalid-remotesync-reconnect-interval.patch) |
| 0212 | Medium | [Reject impossible nova declinations](reports/0212-reject-impossible-nova-declinations.md) | [patch](patches/0212-reject-impossible-nova-declinations.patch) |
| 0213 | Medium | [Reject malformed catalog coordinates](reports/0213-reject-malformed-catalog-coordinates.md) | [patch](patches/0213-reject-malformed-catalog-coordinates.patch) |
| 0214 | Medium | [Ignore invalid command-line coordinates](reports/0214-ignore-invalid-cli-coordinates.md) | [patch](patches/0214-ignore-invalid-cli-coordinates.patch) |
| 0215 | Medium | [Reject invalid scripted sky coordinates](reports/0215-reject-invalid-scripted-sky-coordinates.md) | [patch](patches/0215-reject-invalid-scripted-sky-coordinates.patch) |
| 0216 | Low | [Reject invalid screen-coordinate input](reports/0216-reject-invalid-screen-coordinate-input.md) | [patch](patches/0216-reject-invalid-screen-coordinate-input.patch) |
| 0217 | Medium | [Reject invalid sky image coordinate strings](reports/0217-reject-invalid-sky-image-coordinate-strings.md) | [patch](patches/0217-reject-invalid-sky-image-coordinate-strings.patch) |
| 0218 | Medium | [Reject invalid TLE orbital elements](reports/0218-reject-invalid-tle-orbital-elements.md) | [patch](patches/0218-reject-invalid-tle-orbital-elements.patch) |
| 0219 | Medium | [Reject invalid TLE epochs](reports/0219-reject-invalid-tle-epochs.md) | [patch](patches/0219-reject-invalid-tle-epochs.patch) |
| 0220 | High | [Protect satellite records from truncated updates](reports/0220-protect-satellites-from-truncated-updates.md) | [patch](patches/0220-protect-satellites-from-truncated-updates.patch) |
| 0221 | High | [Protect satellite records from partial CSV updates](reports/0221-protect-satellites-from-partial-csv-updates.md) | [patch](patches/0221-protect-satellites-from-partial-csv-updates.patch) |
| 0222 | Low | [Ignore invalid Scenery3d start views](reports/0222-ignore-invalid-scenery3d-start-view.md) | [patch](patches/0222-ignore-invalid-scenery3d-start-view.patch) |
| 0223 | High | [Stop SIMBAD parsing at the end of a response](reports/0223-stop-simbad-parser-at-end-of-response.md) | [patch](patches/0223-stop-simbad-parser-at-end-of-response.patch) |
| 0224 | Medium | [Map all landscape horizon modes](reports/0224-map-all-landscape-horizon-modes.md) | [patch](patches/0224-map-all-landscape-horizon-modes.patch) |
| 0225 | Medium | [Handle poles in the Mollweide projection](reports/0225-handle-mollweide-projection-poles.md) | [patch](patches/0225-handle-mollweide-projection-poles.patch) |
| 0226 | Medium | [Bound trigonometry in navigational azimuth calculations](reports/0226-bound-navigation-azimuth-trigonometry.md) | [patch](patches/0226-bound-navigation-azimuth-trigonometry.patch) |
| 0227 | Low | [Reject invalid Remote Control location altitudes](reports/0227-reject-invalid-location-altitude.md) | [patch](patches/0227-reject-invalid-location-altitude.patch) |
| 0228 | Medium | [Canonicalize Remote Control location planet names](reports/0228-canonicalize-location-planet-names.md) | [patch](patches/0228-canonicalize-location-planet-names.patch) |
| 0229 | Low | [Stop recursive file listing at symlink cycles](reports/0229-stop-recursive-file-listing-symlink-cycles.md) | [patch](patches/0229-stop-recursive-file-listing-symlink-cycles.patch) |
| 0230 | Medium | [Handle the zenith endpoint in lightweight atmosphere layers](reports/0230-handle-atmosphere-zenith-layer-selection.md) | [patch](patches/0230-handle-atmosphere-zenith-layer-selection.patch) |
| 0231 | Low | [Do not stop star search at an unrelated QHash key](reports/0231-stop-star-search-early-exit-on-qhash-order.md) | [patch](patches/0231-stop-star-search-early-exit-on-qhash-order.patch) |
| 0232 | Low | [Bound power-of-two rounding at integer overflow](reports/0232-bound-power-of-two-overflow.md) | [patch](patches/0232-bound-power-of-two-overflow.patch) |
| 0233 | Low | [Preserve negative command-line altitudes](reports/0233-parse-cli-altitude-with-presence-flag.md) | [patch](patches/0233-parse-cli-altitude-with-presence-flag.patch) |
| 0234 | Low | [Reject invalid command-line sky times](reports/0234-reject-invalid-cli-sky-time.md) | [patch](patches/0234-reject-invalid-cli-sky-time.patch) |
| 0235 | Low | [Reject malformed command-line sky dates](reports/0235-reject-malformed-cli-sky-date.md) | [patch](patches/0235-reject-malformed-cli-sky-date.patch) |
| 0236 | Medium | [Avoid quadratic sky-culture partition construction](reports/0236-avoid-quadratic-sky-culture-partitions.md) | [patch](patches/0236-avoid-quadratic-sky-culture-partitions.patch) |
| 0237 | Low | [Finish linear fader transitions when duration changes](reports/0237-finish-linear-fader-duration-changes.md) | [patch](patches/0237-finish-linear-fader-duration-changes.patch) |
| 0238 | High | [Wait for tile JSON loading threads before destruction](reports/0238-wait-for-json-tile-load-thread.md) | [patch](patches/0238-wait-for-json-tile-load-thread.patch) |
| 0239 | Low | [Preserve OBJ coordinate parse failures](reports/0239-preserve-obj-coordinate-parse-errors.md) | [patch](patches/0239-preserve-obj-coordinate-parse-errors.patch) |
| 0240 | Medium | [Parse inline comments in OBJ and MTL files](reports/0240-support-inline-obj-comments.md) | [patch](patches/0240-support-inline-obj-comments.patch) |
| 0241 | Medium | [Preserve hash characters in INI values](reports/0241-preserve-hash-in-ini-values.md) | [patch](patches/0241-preserve-hash-in-ini-values.patch) |
| 0242 | Medium | [Report INI write failures](reports/0242-report-ini-write-failures.md) | [patch](patches/0242-report-ini-write-failures.patch) |
| 0243 | Medium | [Save observing-list JSON atomically](reports/0243-save-observing-lists-atomically.md) | [patch](patches/0243-save-observing-lists-atomically.patch) |
| 0244 | Medium | [Save satellite catalogs atomically](reports/0244-save-satellite-catalog-atomically.md) | [patch](patches/0244-save-satellite-catalog-atomically.patch) |
| 0245 | Low | [Save recent searches atomically](reports/0245-save-recent-searches-atomically.md) | [patch](patches/0245-save-recent-searches-atomically.patch) |
| 0246 | Low | [Parse empty INI values](reports/0246-parse-empty-ini-values.md) | [patch](patches/0246-parse-empty-ini-values.patch) |
| 0247 | Medium | [Separate comet discovery fields in INI output](reports/0247-separate-comet-discovery-fields.md) | [patch](patches/0247-separate-comet-discovery-fields.patch) |
| 0248 | Low | [Default empty sky culture metadata](reports/0248-default-empty-sky-culture-metadata.md) | [patch](patches/0248-default-empty-sky-culture-metadata.patch) |
| 0249 | Medium | [Fix antipodal location distances](reports/0249-fix-antipodal-location-distances.md) | [patch](patches/0249-fix-antipodal-location-distances.patch) |
| 0250 | Medium | [Use robust geodesics for location distances](reports/0250-use-robust-geodesics-for-location-distances.md) | [patch](patches/0250-use-robust-geodesics-for-location-distances.patch) |
</details>

<details>
<summary>0251–0300</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0251 | Medium | [Release completed online query replies](reports/0251-release-completed-online-query-replies.md) | [patch](patches/0251-release-completed-online-query-replies.patch) |
| 0252 | Medium | [Avoid time sync timestamp overflow](reports/0252-avoid-time-sync-timestamp-overflow.md) | [patch](patches/0252-avoid-time-sync-timestamp-overflow.patch) |
| 0253 | Medium | [Reject non-finite MPC orbital values](reports/0253-reject-nonfinite-mpc-numbers.md) | [patch](patches/0253-reject-nonfinite-mpc-numbers.patch) |
| 0254 | Medium | [Validate SIMBAD result coordinates](reports/0254-validate-simbad-result-coordinates.md) | [patch](patches/0254-validate-simbad-result-coordinates.patch) |
| 0255 | Medium | [Reject non-finite imported pixel coordinates](reports/0255-reject-nonfinite-imported-pixel-coordinates.md) | [patch](patches/0255-reject-nonfinite-imported-pixel-coordinates.patch) |
| 0256 | Low | [Skip non-finite Exoplanet chart points](reports/0256-skip-nonfinite-exoplanet-chart-points.md) | [patch](patches/0256-skip-nonfinite-exoplanet-chart-points.patch) |
| 0257 | Low | [Reject non-finite SIMBAD search positions](reports/0257-reject-nonfinite-simbad-recent-coordinates.md) | [patch](patches/0257-reject-nonfinite-simbad-recent-coordinates.patch) |
| 0258 | Low | [Fix leading-decimal CSS pixel scaling](reports/0258-fix-leading-decimal-css-pixel-scaling.md) | [patch](patches/0258-fix-leading-decimal-css-pixel-scaling.patch) |
| 0259 | Low | [Reject invalid exoplanet coordinates](reports/0259-reject-invalid-exoplanet-coordinates.md) | [patch](patches/0259-reject-invalid-exoplanet-coordinates.patch) |
| 0260 | Medium | [Guard short Creative Commons license strings](reports/0260-guard-short-creative-commons-license.md) | [patch](patches/0260-guard-short-creative-commons-license.patch) |
| 0261 | High | [Prevent HTTP body size overflow](reports/0261-prevent-http-body-size-overflow.md) | [patch](patches/0261-prevent-http-body-size-overflow.patch) |
| 0262 | Medium | [Count fragmented HTTP bytes once](reports/0262-count-fragmented-http-bytes-once.md) | [patch](patches/0262-count-fragmented-http-bytes-once.patch) |
| 0263 | Medium | [Parse multipart boundary parameters](reports/0263-parse-multipart-boundary-parameter.md) | [patch](patches/0263-parse-multipart-boundary-parameter.patch) |
| 0264 | High | [Reject conflicting Content-Length headers](reports/0264-reject-conflicting-content-length.md) | [patch](patches/0264-reject-conflicting-content-length.patch) |
| 0265 | Medium | [Clamp the sporadic meteor rate](reports/0265-clamp-sporadic-meteor-rate.md) | [patch](patches/0265-clamp-sporadic-meteor-rate.patch) |
| 0266 | Medium | [Reject ISO dates outside the supported range](reports/0266-reject-out-of-range-iso-dates.md) | [patch](patches/0266-reject-out-of-range-iso-dates.patch) |
| 0267 | Medium | [Preserve light pollution in serialized locations](reports/0267-preserve-location-light-pollution.md) | [patch](patches/0267-preserve-location-light-pollution.patch) |
| 0268 | Medium | [Reject invalid Astrometry submission IDs](reports/0268-reject-invalid-astrometry-submission-id.md) | [patch](patches/0268-reject-invalid-astrometry-submission-id.patch) |
| 0269 | Medium | [Keep invalid telescope configurations open](reports/0269-keep-invalid-telescope-configs-open.md) | [patch](patches/0269-keep-invalid-telescope-configs-open.patch) |
| 0270 | Medium | [Complete partial JSON device writes](reports/0270-complete-partial-json-device-writes.md) | [patch](patches/0270-complete-partial-json-device-writes.patch) |
| 0271 | Medium | [Write script output as UTF-8](reports/0271-write-script-output-as-utf8.md) | [patch](patches/0271-write-script-output-as-utf8.patch) |
| 0272 | Medium | [Reject partial satellite downloads](reports/0272-reject-partial-satellite-download-writes.md) | [patch](patches/0272-reject-partial-satellite-download-writes.patch) |
| 0273 | Medium | [Reject undersized lens-calibration images](reports/0273-reject-too-small-lens-images.md) | [patch](patches/0273-reject-too-small-lens-images.patch) |
| 0274 | Medium | [Handle the equal-area antipode singularity](reports/0274-handle-equal-area-antipode-singularity.md) | [patch](patches/0274-handle-equal-area-antipode-singularity.patch) |
| 0275 | Medium | [Clamp eclipse angle cosines before acos](reports/0275-clamp-eclipse-angle-cosines.md) | [patch](patches/0275-clamp-eclipse-angle-cosines.patch) |
| 0276 | Medium | [Clamp the Observability angular separation cosine](reports/0276-clamp-observability-angular-separation.md) | [patch](patches/0276-clamp-observability-angular-separation.patch) |
| 0277 | Medium | [Clamp the minor-planet phase-angle cosine](reports/0277-clamp-minor-planet-phase-angle.md) | [patch](patches/0277-clamp-minor-planet-phase-angle.patch) |
| 0278 | Medium | [Clamp planetary phase and elongation cosines](reports/0278-clamp-planet-triangle-cosines.md) | [patch](patches/0278-clamp-planet-triangle-cosines.patch) |
| 0279 | Medium | [Handle repeated vertices in closed convex polygon rings](reports/0279-handle-closed-convex-polygon-edges.md) | [patch](patches/0279-handle-closed-convex-polygon-edges.patch) |
| 0280 | Medium | [Fix spherical-cap area overlap results](reports/0280-fix-spherical-cap-area-overlap.md) | [patch](patches/0280-fix-spherical-cap-area-overlap.patch) |
| 0281 | Low | [Fix diameter overlap for full-sky caps](reports/0281-fix-full-sky-diameter-overlap.md) | [patch](patches/0281-fix-full-sky-diameter-overlap.patch) |
| 0282 | Medium | [Reject antipodal endpoints in great-circle intersections](reports/0282-reject-antipodal-great-circle-endpoints.md) | [patch](patches/0282-reject-antipodal-great-circle-endpoints.patch) |
| 0283 | Medium | [Improve Mollweide accuracy near the poles](reports/0283-improve-mollweide-near-pole-accuracy.md) | [patch](patches/0283-improve-mollweide-near-pole-accuracy.patch) |
| 0284 | Medium | [Clamp the satellite phase-angle cosine](reports/0284-clamp-satellite-phase-angle.md) | [patch](patches/0284-clamp-satellite-phase-angle.patch) |
| 0285 | Medium | [Reject degenerate OBJ triangles](reports/0285-reject-degenerate-obj-triangles.md) | [patch](patches/0285-reject-degenerate-obj-triangles.patch) |
| 0286 | Medium | [Keep generated OBJ tangents finite](reports/0286-keep-obj-tangents-finite.md) | [patch](patches/0286-keep-obj-tangents-finite.patch) |
| 0287 | Medium | [Handle cancelled generated OBJ normals](reports/0287-fallback-for-cancelled-obj-normals.md) | [patch](patches/0287-fallback-for-cancelled-obj-normals.patch) |
| 0288 | Low | [Clear OBJ state before file loading](reports/0288-clear-obj-state-before-file-load.md) | [patch](patches/0288-clear-obj-state-before-file-load.patch) |
| 0289 | Low | [Guard malformed MTL illumination values](reports/0289-guard-invalid-mtl-illumination.md) | [patch](patches/0289-guard-invalid-mtl-illumination.patch) |
| 0290 | Medium | [Reject unsupported HiPS orders](reports/0290-reject-unsupported-hips-orders.md) | [patch](patches/0290-reject-unsupported-hips-orders.patch) |
| 0291 | Medium | [Reject invalid initial view positions](reports/0291-reject-invalid-initial-view-position.md) | [patch](patches/0291-reject-invalid-initial-view-position.patch) |
| 0292 | Medium | [Validate saved field-of-view settings](reports/0292-validate-saved-field-of-view-settings.md) | [patch](patches/0292-validate-saved-field-of-view-settings.patch) |
| 0293 | Medium | [Reject out-of-range telescope TCP ports](reports/0293-reject-out-of-range-telescope-tcp-ports.md) | [patch](patches/0293-reject-out-of-range-telescope-tcp-ports.patch) |
| 0294 | Low | [Validate INDI and LX200 TCP ports](reports/0294-validate-indi-and-lx200-tcp-ports.md) | [patch](patches/0294-validate-indi-and-lx200-tcp-ports.patch) |
| 0295 | Medium | [Prevent HTTP request limit overflow](reports/0295-prevent-http-request-limit-overflow.md) | [patch](patches/0295-prevent-http-request-limit-overflow.patch) |
| 0296 | Low | [Default nonpositive HTTP request limits](reports/0296-default-nonpositive-http-request-limits.md) | [patch](patches/0296-default-nonpositive-http-request-limits.patch) |
| 0297 | Medium | [Bound Preetham atmosphere grid indices](reports/0297-bound-preetham-atmosphere-grid-indices.md) | [patch](patches/0297-bound-preetham-atmosphere-grid-indices.patch) |
| 0298 | Medium | [Bound satellite orbit settings](reports/0298-bound-satellite-orbit-settings.md) | [patch](patches/0298-bound-satellite-orbit-settings.patch) |
| 0299 | Medium | [Finalize failed satellite import downloads](reports/0299-finalize-failed-satellite-import-downloads.md) | [patch](patches/0299-finalize-failed-satellite-import-downloads.patch) |
| 0300 | Medium | [Validate custom spheric-mirror grids](reports/0300-validate-custom-spheric-mirror-grid.md) | [patch](patches/0300-validate-custom-spheric-mirror-grid.patch) |
</details>

<details>
<summary>0301–0350</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0301 | Medium | [Validate Alpaca response fields](reports/0301-validate-alpaca-response-fields.md) | [patch](patches/0301-validate-alpaca-response-fields.patch) |
| 0302 | Medium | [Parse satellite sources atomically](reports/0302-parse-satellite-sources-atomically.md) | [patch](patches/0302-parse-satellite-sources-atomically.patch) |
| 0303 | Medium | [Escape AstroCalc CSV fields](reports/0303-escape-astrocatalog-csv-fields.md) | [patch](patches/0303-escape-astrocatalog-csv-fields.patch) |
| 0304 | Medium | [Escape Satellite flare CSV fields](reports/0304-escape-satellite-flare-csv-fields.md) | [patch](patches/0304-escape-satellite-flare-csv-fields.patch) |
| 0305 | Medium | [Write persistent JSON atomically](reports/0305-write-persistent-json-atomically.md) | [patch](patches/0305-write-persistent-json-atomically.patch) |
| 0306 | Medium | [Preserve installed star catalogs during downloads](reports/0306-preserve-star-catalog-downloads.md) | [patch](patches/0306-preserve-star-catalog-downloads.patch) |
| 0307 | Low | [Validate saved dialog geometry](reports/0307-validate-saved-dialog-geometry.md) | [patch](patches/0307-validate-saved-dialog-geometry.patch) |
| 0308 | Low | [Reject invalid asteroid epoch tables](reports/0308-reject-invalid-asteroid-epoch-tables.md) | [patch](patches/0308-reject-invalid-asteroid-epoch-tables.patch) |
| 0309 | Medium | [Handle invalid observing list JSON](reports/0309-handle-invalid-observing-list-json.md) | [patch](patches/0309-handle-invalid-observing-list-json.patch) |
| 0310 | Medium | [Handle invalid persistent custom object JSON](reports/0310-handle-invalid-custom-object-json.md) | [patch](patches/0310-handle-invalid-custom-object-json.patch) |
| 0311 | Medium | [Fall back from invalid star catalog configuration](reports/0311-fallback-from-invalid-star-catalog-config.md) | [patch](patches/0311-fallback-from-invalid-star-catalog-config.patch) |
| 0312 | Medium | [Handle invalid telescope slew points JSON](reports/0312-handle-invalid-slew-points-json.md) | [patch](patches/0312-handle-invalid-slew-points-json.patch) |
| 0313 | Medium | [Handle invalid Telescope Control JSON](reports/0313-handle-invalid-telescope-control-json.md) | [patch](patches/0313-handle-invalid-telescope-control-json.patch) |
| 0314 | Medium | [Ignore empty octahedron contours](reports/0314-ignore-empty-octahedron-contours.md) | [patch](patches/0314-ignore-empty-octahedron-contours.patch) |
| 0315 | Medium | [Ignore paths with fewer than two points](reports/0315-ignore-short-painter-paths.md) | [patch](patches/0315-ignore-short-painter-paths.patch) |
| 0316 | High | [Ignore empty great-circle loops](reports/0316-ignore-empty-great-circle-loops.md) | [patch](patches/0316-ignore-empty-great-circle-loops.patch) |
| 0317 | High | [Handle empty convex polygon operations](reports/0317-handle-empty-convex-polygon-operations.md) | [patch](patches/0317-handle-empty-convex-polygon-operations.patch) |
| 0318 | Medium | [Include all directions in star search bounds](reports/0318-include-all-star-search-directions.md) | [patch](patches/0318-include-all-star-search-directions.patch) |
| 0319 | High | [Validate star catalog zone tables](reports/0319-validate-star-catalog-zone-tables.md) | [patch](patches/0319-validate-star-catalog-zone-tables.patch) |
| 0320 | High | [Validate star catalog zone sizes](reports/0320-validate-star-catalog-zone-sizes.md) | [patch](patches/0320-validate-star-catalog-zone-sizes.patch) |
| 0321 | Medium | [Hash large star catalogs safely](reports/0321-hash-large-star-catalogs-safely.md) | [patch](patches/0321-hash-large-star-catalogs-safely.patch) |
| 0322 | Low | [Release rejected star catalog files](reports/0322-release-rejected-star-catalog-files.md) | [patch](patches/0322-release-rejected-star-catalog-files.patch) |
| 0323 | Medium | [Avoid unallocated geodesic leaf triangles](reports/0323-avoid-unallocated-geodesic-leaf-triangles.md) | [patch](patches/0323-avoid-unallocated-geodesic-leaf-triangles.patch) |
| 0324 | Medium | [Handle short triangle fans](reports/0324-handle-short-triangle-fans.md) | [patch](patches/0324-handle-short-triangle-fans.patch) |
| 0325 | Medium | [Keep search selection in range](reports/0325-keep-search-selection-in-range.md) | [patch](patches/0325-keep-search-selection-in-range.patch) |
| 0326 | Medium | [Advance TUI months across year boundaries](reports/0326-advance-tui-month-across-year-boundary.md) | [patch](patches/0326-advance-tui-month-across-year-boundary.patch) |
| 0327 | Medium | [Allow numeric entry for all TUI date fields](reports/0327-allow-numeric-entry-for-all-tui-date-fields.md) | [patch](patches/0327-allow-numeric-entry-for-all-tui-date-fields.patch) |
| 0328 | Medium | [Replace initial TUI double on digit entry](reports/0328-replace-initial-tui-double-on-digit-entry.md) | [patch](patches/0328-replace-initial-tui-double-on-digit-entry.patch) |
| 0329 | Low | [Emit TUI boolean changes once](reports/0329-emit-tui-boolean-changes-once.md) | [patch](patches/0329-emit-tui-boolean-changes-once.patch) |
| 0330 | Medium | [Handle descending calendar intervals](reports/0330-fix-descending-calendar-intervals.md) | [patch](patches/0330-fix-descending-calendar-intervals.patch) |
| 0331 | Medium | [Preserve the sign of zero in DMS coordinates](reports/0331-preserve-sign-of-zero-in-dms-coordinates.md) | [patch](patches/0331-preserve-sign-of-zero-in-dms-coordinates.patch) |
| 0332 | Low | [Accept negative asteroid Julian epochs](reports/0332-accept-negative-asteroid-julian-epochs.md) | [patch](patches/0332-accept-negative-asteroid-julian-epochs.patch) |
| 0333 | Medium | [Handle invalid star catalog magnitude ranges](reports/0333-handle-invalid-star-catalog-magnitude-ranges.md) | [patch](patches/0333-handle-invalid-star-catalog-magnitude-ranges.patch) |
| 0334 | Medium | [Reject impossible CLI dates](reports/0334-reject-impossible-cli-dates.md) | [patch](patches/0334-reject-impossible-cli-dates.patch) |
| 0335 | Medium | [Load multiple OBJ material libraries](reports/0335-load-multiple-obj-material-libraries.md) | [patch](patches/0335-load-multiple-obj-material-libraries.patch) |
| 0336 | Medium | [Skip degenerate OBJ faces](reports/0336-skip-degenerate-obj-faces.md) | [patch](patches/0336-skip-degenerate-obj-faces.patch) |
| 0337 | Medium | [Clamp ephemeris marker step](reports/0337-clamp-ephemeris-data-step.md) | [patch](patches/0337-clamp-ephemeris-data-step.patch) |
| 0338 | Medium | [Keep ephemeris paths grouped by object](reports/0338-group-ephemeris-paths-by-object.md) | [patch](patches/0338-group-ephemeris-paths-by-object.patch) |
| 0339 | Medium | [Validate the ephemeris data limit](reports/0339-validate-ephemeris-data-limit.md) | [patch](patches/0339-validate-ephemeris-data-limit.patch) |
| 0340 | Medium | [Select ephemeris now markers by object](reports/0340-select-ephemeris-now-markers-by-object.md) | [patch](patches/0340-select-ephemeris-now-markers-by-object.patch) |
| 0341 | Medium | [Bound the ephemeris anti-clutter radius](reports/0341-bound-ephemeris-anticlutter-radius.md) | [patch](patches/0341-bound-ephemeris-anticlutter-radius.patch) |
| 0342 | Medium | [Bound Solar System line thickness settings](reports/0342-bound-solar-system-line-thickness.md) | [patch](patches/0342-bound-solar-system-line-thickness.patch) |
| 0343 | Medium | [Bound AstroCalc ephemeris sample counts](reports/0343-bound-ephemeris-sample-count.md) | [patch](patches/0343-bound-ephemeris-sample-count.patch) |
| 0344 | Medium | [Bound satellite orbit update slot conversion](reports/0344-bound-satellite-orbit-update-slots.md) | [patch](patches/0344-bound-satellite-orbit-update-slots.patch) |
| 0345 | Medium | [Reject invalid script rates and bound movement duration](reports/0345-reject-invalid-script-rates-and-bound-movement-duration.md) | [patch](patches/0345-reject-invalid-script-rates-and-bound-movement-duration.patch) |
| 0346 | Medium | [Reject non-string spherical-region operators](reports/0346-reject-nonnumeric-spherical-region-operators.md) | [patch](patches/0346-reject-nonnumeric-spherical-region-operators.patch) |
| 0347 | Medium | [Reject unknown spherical-region stream types](reports/0347-reject-unknown-spherical-region-stream-types.md) | [patch](patches/0347-reject-unknown-spherical-region-stream-types.patch) |
| 0348 | Medium | [Preserve locations when stream reads fail](reports/0348-preserve-location-on-failed-stream-read.md) | [patch](patches/0348-preserve-location-on-failed-stream-read.patch) |
| 0349 | Medium | [Reject invalid vertex-array primitive types](reports/0349-reject-invalid-vertex-array-primitives.md) | [patch](patches/0349-reject-invalid-vertex-array-primitives.patch) |
| 0350 | Medium | [Validate serialized vertex-array data](reports/0350-validate-serialized-vertex-array-data.md) | [patch](patches/0350-validate-serialized-vertex-array-data.patch) |
</details>

<details>
<summary>0351–0400</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0351 | Medium | [Reject invalid serialized spherical points](reports/0351-reject-invalid-serialized-spherical-points.md) | [patch](patches/0351-reject-invalid-serialized-spherical-points.patch) |
| 0352 | Medium | [Validate serialized spherical caps](reports/0352-validate-serialized-spherical-caps.md) | [patch](patches/0352-validate-serialized-spherical-caps.patch) |
| 0353 | Medium | [Round-trip empty convex polygons](reports/0353-round-trip-empty-convex-polygons.md) | [patch](patches/0353-round-trip-empty-convex-polygons.patch) |
| 0354 | Medium | [Validate serialized convex polygons](reports/0354-validate-serialized-convex-polygons.md) | [patch](patches/0354-validate-serialized-convex-polygons.patch) |
| 0355 | Medium | [Reject non-finite landscape texture coordinates](reports/0355-reject-nonfinite-landscape-texture-coordinates.md) | [patch](patches/0355-reject-nonfinite-landscape-texture-coordinates.patch) |
| 0356 | Low | [Clamp spherical-cap radii](reports/0356-clamp-spherical-cap-radii.md) | [patch](patches/0356-clamp-spherical-cap-radii.patch) |
| 0357 | Low | [Guard atmosphere azimuth singularities](reports/0357-guard-atmosphere-azimuth-singularities.md) | [patch](patches/0357-guard-atmosphere-azimuth-singularities.patch) |
| 0358 | Medium | [Preserve spherical-region enlargement sentinels](reports/0358-preserve-spherical-region-enlargement-sentinels.md) | [patch](patches/0358-preserve-spherical-region-enlargement-sentinels.patch) |
| 0359 | Low | [Reject non-finite manual-import colors](reports/0359-reject-nonfinite-manual-import-colors.md) | [patch](patches/0359-reject-nonfinite-manual-import-colors.patch) |
| 0360 | Medium | [Avoid the RemoteSync shutdown loop](reports/0360-avoid-remotesync-shutdown-loop.md) | [patch](patches/0360-avoid-remotesync-shutdown-loop.patch) |
| 0361 | Medium | [Match the Mollweide shader near the poles](reports/0361-match-mollweide-shader-at-poles.md) | [patch](patches/0361-match-mollweide-shader-at-poles.patch) |
| 0362 | Medium | [Reject zero orthographic directions](reports/0362-reject-zero-orthographic-directions.md) | [patch](patches/0362-reject-zero-orthographic-directions.patch) |
| 0363 | Medium | [Reject singular plate-solver matrices](reports/0363-reject-singular-plate-solver-matrices.md) | [patch](patches/0363-reject-singular-plate-solver-matrices.patch) |
| 0364 | Medium | [Preserve Solar System configuration exports](reports/0364-preserve-solar-system-config-exports.md) | [patch](patches/0364-preserve-solar-system-config-exports.patch) |
| 0365 | Medium | [Replace Solar System configuration files atomically](reports/0365-atomic-solar-system-config-replacement.md) | [patch](patches/0365-atomic-solar-system-config-replacement.patch) |
| 0366 | Medium | [Validate the ShowMySky resolution setting](reports/0366-validate-atmosphere-resolution-config.md) | [patch](patches/0366-validate-atmosphere-resolution-config.patch) |
| 0367 | Medium | [Reject invalid RTS2 positions](reports/0367-reject-invalid-rts2-positions.md) | [patch](patches/0367-reject-invalid-rts2-positions.patch) |
| 0368 | Low | [Delete finished RTS2 replies](reports/0368-delete-finished-rts2-replies.md) | [patch](patches/0368-delete-finished-rts2-replies.patch) |
| 0369 | Medium | [Prevent zero-sized ShowMySky render targets](reports/0369-prevent-zero-atmosphere-target-dimensions.md) | [patch](patches/0369-prevent-zero-atmosphere-target-dimensions.patch) |
| 0370 | Medium | [Validate NexStar position frames](reports/0370-validate-nexstar-position-frames.md) | [patch](patches/0370-validate-nexstar-position-frames.patch) |
| 0371 | Low | [Default-construct the RTS2 network manager](reports/0371-default-construct-rts2-network-manager.md) | [patch](patches/0371-default-construct-rts2-network-manager.patch) |
| 0372 | Medium | [Validate LX200 position frames](reports/0372-validate-lx200-position-frames.md) | [patch](patches/0372-validate-lx200-position-frames.patch) |
| 0373 | Medium | [Recreate viewport effects after window resize](reports/0373-recreate-viewport-effect-on-resize.md) | [patch](patches/0373-recreate-viewport-effect-on-resize.patch) |
| 0374 | Low | [Delete finished satellite download replies](reports/0374-delete-finished-satellite-replies.md) | [patch](patches/0374-delete-finished-satellite-replies.patch) |
| 0375 | Medium | [Cancel replies when HiPS JSON tiles are destroyed](reports/0375-cancel-hips-json-tile-replies.md) | [patch](patches/0375-cancel-hips-json-tile-replies.patch) |
| 0376 | Medium | [Preserve ASCOM coordinates when a property read fails](reports/0376-preserve-ascom-coordinates-on-read-failure.md) | [patch](patches/0376-preserve-ascom-coordinates-on-read-failure.patch) |
| 0377 | Medium | [Test HiPS reply cleanup](reports/0377-test-hips-reply-cleanup.md) | [patch](patches/0377-test-hips-reply-cleanup.patch) |
| 0378 | Medium | [Reject dates in the Gregorian cutover gap](reports/0378-reject-gregorian-cutover-gap.md) | [patch](patches/0378-reject-gregorian-cutover-gap.patch) |
| 0379 | Medium | [Validate texture decimation and output dimensions](reports/0379-validate-texture-decimation-and-size.md) | [patch](patches/0379-validate-texture-decimation-and-size.patch) |
| 0380 | Low | [Reject out-of-range RemoteControl time requests](reports/0380-reject-out-of-range-remote-time.md) | [patch](patches/0380-reject-out-of-range-remote-time.patch) |
| 0381 | Medium | [Normalize RemoteControl direction vectors safely](reports/0381-normalize-remote-view-vectors-safely.md) | [patch](patches/0381-normalize-remote-view-vectors-safely.patch) |
| 0382 | Low | [Reject invalid custom-object directions](reports/0382-reject-invalid-custom-object-directions.md) | [patch](patches/0382-reject-invalid-custom-object-directions.patch) |
| 0383 | Medium | [Abort multipart requests on temporary-file errors](reports/0383-abort-multipart-requests-on-temp-file-errors.md) | [patch](patches/0383-abort-multipart-requests-on-temp-file-errors.patch) |
| 0384 | Low | [Reject unknown planet names in location updates](reports/0384-reject-unknown-location-planets.md) | [patch](patches/0384-reject-unknown-location-planets.patch) |
| 0385 | Medium | [Finish updates with invalid satellite sources](reports/0385-finish-updates-with-invalid-satellite-sources.md) | [patch](patches/0385-finish-updates-with-invalid-satellite-sources.patch) |
| 0386 | Low | [Reject truncated spherical polygon streams](reports/0386-reject-truncated-spherical-polygon-streams.md) | [patch](patches/0386-reject-truncated-spherical-polygon-streams.patch) |
| 0387 | Low | [Reject truncated DSO catalog records](reports/0387-reject-truncated-dso-catalog-records.md) | [patch](patches/0387-reject-truncated-dso-catalog-records.patch) |
| 0388 | High | [Remove the dangling artwork intensity callback](reports/0388-remove-dangling-artwork-intensity-callback.md) | [patch](patches/0388-remove-dangling-artwork-intensity-callback.patch) |
| 0389 | Medium | [Match catalog download replies](reports/0389-match-catalog-download-replies.md) | [patch](patches/0389-match-catalog-download-replies.patch) |
| 0390 | Medium | [Keep satellite import idle when no requests start](reports/0390-keep-satellite-import-idle-without-requests.md) | [patch](patches/0390-keep-satellite-import-idle-without-requests.patch) |
| 0391 | Low | [Validate preset sky time before timezone conversion](reports/0391-validate-preset-sky-time-before-timezone-conversion.md) | [patch](patches/0391-validate-preset-sky-time-before-timezone-conversion.patch) |
| 0392 | High | [Remove dangling constellation style callbacks](reports/0392-remove-dangling-constellation-style-callbacks.md) | [patch](patches/0392-remove-dangling-constellation-style-callbacks.patch) |
| 0393 | High | [Bind location permission callbacks to the manager lifetime](reports/0393-bind-location-permission-callbacks-to-manager-lifetime.md) | [patch](patches/0393-bind-location-permission-callbacks-to-manager-lifetime.patch) |
| 0394 | Medium | [Reject angle measurement points outside the projection](reports/0394-reject-angle-measurement-points-outside-projection.md) | [patch](patches/0394-reject-angle-measurement-points-outside-projection.patch) |
| 0395 | Low | [Compare HiPS versions without overflow](reports/0395-compare-hips-versions-without-overflow.md) | [patch](patches/0395-compare-hips-versions-without-overflow.patch) |
| 0396 | Medium | [Schedule failed multi-level JSON tiles for cleanup](reports/0396-schedule-failed-multilevel-json-tiles-for-cleanup.md) | [patch](patches/0396-schedule-failed-multilevel-json-tiles-for-cleanup.patch) |
| 0397 | Low | [Delete completed HiPS source replies](reports/0397-delete-completed-hips-source-replies.md) | [patch](patches/0397-delete-completed-hips-source-replies.patch) |
| 0398 | Medium | [Snapshot satellite replies before aborting](reports/0398-snapshot-satellite-replies-before-abort.md) | [patch](patches/0398-snapshot-satellite-replies-before-abort.patch) |
| 0399 | Low | [Preserve the final star type list entry](reports/0399-preserve-star-list-final-line.md) | [patch](patches/0399-preserve-star-list-final-line.patch) |
| 0400 | Medium | [Delete RemoteSync peers before message handlers](reports/0400-delete-remotesync-peers-before-handlers.md) | [patch](patches/0400-delete-remotesync-peers-before-handlers.patch) |
</details>

<details>
<summary>0401–0450</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0401 | Medium | [Validate linked HiPS order ranges](reports/0401-validate-linked-hips-order-ranges.md) | [patch](patches/0401-validate-linked-hips-order-ranges.patch) |
| 0402 | High | [Keep Planet OBJ loads independent of their owner](reports/0402-keep-planet-obj-loads-independent-of-owner.md) | [patch](patches/0402-keep-planet-obj-loads-independent-of-owner.patch) |
| 0403 | Low | [Parent the TelescopeTCP socket](reports/0403-parent-telescope-tcp-socket.md) | [patch](patches/0403-parent-telescope-tcp-socket.patch) |
| 0404 | Medium | [Reject overflowing asteroid angle conversions](reports/0404-reject-overflowing-asteroid-angles.md) | [patch](patches/0404-reject-overflowing-asteroid-angles.patch) |
| 0405 | Low | [Preserve Observability events on January 1](reports/0405-preserve-observability-events-on-january-first.md) | [patch](patches/0405-preserve-observability-events-on-january-first.patch) |
| 0406 | Medium | [Validate the Scenery3d shadow split weight](reports/0406-validate-shadow-split-weight.md) | [patch](patches/0406-validate-shadow-split-weight.patch) |
| 0407 | High | [Guard return home against missing planets](reports/0407-guard-return-home-against-missing-planets.md) | [patch](patches/0407-guard-return-home-against-missing-planets.patch) |
| 0408 | High | [Avoid stale references during solar-eclipse refinement](reports/0408-avoid-stale-solar-eclipse-references.md) | [patch](patches/0408-avoid-stale-solar-eclipse-references.patch) |
| 0409 | High | [Confine view asset requests to their directory](reports/0409-confine-view-assets-to-their-directory.md) | [patch](patches/0409-confine-view-assets-to-their-directory.patch) |
| 0410 | Medium | [Select the shadow split from scene extents](reports/0410-select-shadow-split-from-scene-extents.md) | [patch](patches/0410-select-shadow-split-from-scene-extents.patch) |
| 0411 | Medium | [Clear chart data when reloading the exoplanet catalog](reports/0411-clear-chart-data-on-catalog-reload.md) | [patch](patches/0411-clear-chart-data-on-catalog-reload.patch) |
| 0412 | High | [Reject nonpositive CCD binning](reports/0412-reject-nonpositive-ccd-binning.md) | [patch](patches/0412-reject-nonpositive-ccd-binning.patch) |
| 0413 | Medium | [Defer proportional video resizing until metadata is available](reports/0413-defer-video-resize-until-metadata.md) | [patch](patches/0413-defer-video-resize-until-metadata.patch) |
| 0414 | Medium | [Scale pulsar proper motion in milliarcseconds](reports/0414-scale-pulsar-proper-motion-correctly.md) | [patch](patches/0414-scale-pulsar-proper-motion-correctly.patch) |
| 0415 | Medium | [Guard invalid sky-culture partitions before use](reports/0415-guard-invalid-sky-culture-partitions.md) | [patch](patches/0415-guard-invalid-sky-culture-partitions.patch) |
| 0416 | Medium | [Apply the south-azimuth reference once](reports/0416-apply-south-azimuth-reference-once.md) | [patch](patches/0416-apply-south-azimuth-reference-once.patch) |
| 0417 | Medium | [Reject invalid telescope focal lengths](reports/0417-reject-invalid-telescope-focal-length.md) | [patch](patches/0417-reject-invalid-telescope-focal-length.patch) |
| 0418 | Medium | [Validate supernova peak dates](reports/0418-validate-supernova-peak-dates.md) | [patch](patches/0418-validate-supernova-peak-dates.patch) |
| 0419 | Medium | [Reject unsupported meteor shower activity years](reports/0419-reject-invalid-meteor-shower-years.md) | [patch](patches/0419-reject-invalid-meteor-shower-years.patch) |
| 0420 | Medium | [Reject collinear Sky Culture Maker artwork anchors](reports/0420-reject-collinear-skculture-artwork-anchors.md) | [patch](patches/0420-reject-collinear-skculture-artwork-anchors.patch) |
| 0421 | High | [Confine Sky Culture Maker archive extraction](reports/0421-confine-skyculture-archive-extraction.md) | [patch](patches/0421-confine-skyculture-archive-extraction.patch) |
| 0422 | Low | [Handle extreme place population settings](reports/0422-handle-extreme-place-population-settings.md) | [patch](patches/0422-handle-extreme-place-population-settings.patch) |
| 0423 | Medium | [Reject invalid Oculars lens multipliers](reports/0423-reject-invalid-lens-multipliers.md) | [patch](patches/0423-reject-invalid-lens-multipliers.patch) |
| 0424 | High | [Bound aircraft angle normalization](reports/0424-bound-aircraft-angle-normalization.md) | [patch](patches/0424-bound-aircraft-angle-normalization.patch) |
| 0425 | Medium | [Fall back from invalid spherical mirror projector positions](reports/0425-fallback-for-invalid-spheric-mirror-projectors.md) | [patch](patches/0425-fallback-for-invalid-spheric-mirror-projectors.patch) |
| 0426 | Medium | [Detect right-to-left regional locales](reports/0426-detect-regional-rtl-locales.md) | [patch](patches/0426-detect-regional-rtl-locales.patch) |
| 0427 | Medium | [Calculate hour angle from unrefracted coordinates](reports/0427-calculate-hour-angle-before-refraction.md) | [patch](patches/0427-calculate-hour-angle-before-refraction.patch) |
| 0428 | Medium | [Cancel a previous AAVSO query before replacement](reports/0428-cancel-previous-aavso-query.md) | [patch](patches/0428-cancel-previous-aavso-query.patch) |
| 0429 | Medium | [Hold the newest telescope position for future query times](reports/0429-hold-newest-telescope-position.md) | [patch](patches/0429-hold-newest-telescope-position.patch) |
| 0430 | Medium | [Reject invalid Sky Culture Maker territory coordinates](reports/0430-reject-invalid-sky-culture-territory-coordinates.md) | [patch](patches/0430-reject-invalid-sky-culture-territory-coordinates.patch) |
| 0431 | Medium | [Avoid overflow in Sky Culture Maker time-range merges](reports/0431-avoid-overflow-in-sky-culture-merge.md) | [patch](patches/0431-avoid-overflow-in-sky-culture-merge.patch) |
| 0432 | Medium | [Clamp pointer coordinates before spherical-mirror grid lookup](reports/0432-clamp-spherical-mirror-pointer-coordinates.md) | [patch](patches/0432-clamp-spherical-mirror-pointer-coordinates.patch) |
| 0433 | Medium | [Converge planet rise and set corrections by magnitude](reports/0433-converge-planet-rise-set-corrections-by-magnitude.md) | [patch](patches/0433-converge-planet-rise-set-corrections-by-magnitude.patch) |
| 0434 | Medium | [Reject physically invalid binary orbits](reports/0434-reject-physically-invalid-binary-orbits.md) | [patch](patches/0434-reject-physically-invalid-binary-orbits.patch) |
| 0435 | Medium | [Time out stalled SIMBAD requests](reports/0435-timeout-stalled-simbad-requests.md) | [patch](patches/0435-timeout-stalled-simbad-requests.patch) |
| 0436 | Low | [Bound hyperbolic eccentric anomaly iterations](reports/0436-bound-hyperbolic-eccentric-anomaly-iterations.md) | [patch](patches/0436-bound-hyperbolic-eccentric-anomaly-iterations.patch) |
| 0437 | Medium | [Reload restored Meteor Showers catalogs](reports/0437-reload-restored-meteor-shower-catalog.md) | [patch](patches/0437-reload-restored-meteor-shower-catalog.patch) |
| 0438 | Medium | [Abort HiPS properties requests on survey deletion](reports/0438-abort-hips-properties-replies.md) | [patch](patches/0438-abort-hips-properties-replies.patch) |
| 0439 | Medium | [Reject stale automatic location results](reports/0439-reject-stale-ip-location-results.md) | [patch](patches/0439-reject-stale-ip-location-results.patch) |
| 0440 | Medium | [Finish failed Help update checks](reports/0440-finish-help-update-errors.md) | [patch](patches/0440-finish-help-update-errors.patch) |
| 0441 | Medium | [Reject out-of-range CLI longitude](reports/0441-reject-out-of-range-cli-longitude.md) | [patch](patches/0441-reject-out-of-range-cli-longitude.patch) |
| 0442 | Medium | [Honor AltAz script moves in other mount modes](reports/0442-honor-altazi-script-moves.md) | [patch](patches/0442-honor-altazi-script-moves.patch) |
| 0443 | Low | [Return failure for invalid CLI options](reports/0443-return-failure-for-invalid-cli-options.md) | [patch](patches/0443-return-failure-for-invalid-cli-options.patch) |
| 0444 | Medium | [Move selected objects in Galactic mount modes](reports/0444-move-selected-object-in-galactic-modes.md) | [patch](patches/0444-move-selected-object-in-galactic-modes.patch) |
| 0445 | Medium | [Avoid overflow in MPC semimajor-axis classification](reports/0445-avoid-mpc-semimajor-axis-cast-overflow.md) | [patch](patches/0445-avoid-mpc-semimajor-axis-cast-overflow.patch) |
| 0446 | Low | [Ignore cancelled satellite file selection](reports/0446-ignore-cancelled-satellite-file-selection.md) | [patch](patches/0446-ignore-cancelled-satellite-file-selection.patch) |
| 0447 | Medium | [Normalize invalid movement durations](reports/0447-normalize-invalid-movement-durations.md) | [patch](patches/0447-normalize-invalid-movement-durations.patch) |
| 0448 | Medium | [Fix old-style landscape opacity sampling](reports/0448-fix-landscape-opacity-pixel-sampling.md) | [patch](patches/0448-fix-landscape-opacity-pixel-sampling.patch) |
| 0449 | Medium | [Preserve digits in MPC minor-planet names](reports/0449-preserve-mpc-minor-planet-name-digits.md) | [patch](patches/0449-preserve-mpc-minor-planet-name-digits.patch) |
| 0450 | Medium | [Reject non-finite angle conversions](reports/0450-reject-nonfinite-angle-parsing.md) | [patch](patches/0450-reject-nonfinite-angle-parsing.patch) |
</details>

<details>
<summary>0451–0500</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0451 | Medium | [Cap MPC comet orbit validity before conversion](reports/0451-cap-mpc-comet-orbit-validity.md) | [patch](patches/0451-cap-mpc-comet-orbit-validity.patch) |
| 0452 | Low | [Stabilize Mosaic Camera coordinate normalization](reports/0452-stabilize-mosaic-camera-coordinate-normalization.md) | [patch](patches/0452-stabilize-mosaic-camera-coordinate-normalization.patch) |
| 0453 | Medium | [Reject invalid Scenery3d stored views](reports/0453-reject-invalid-scenery3d-stored-views.md) | [patch](patches/0453-reject-invalid-scenery3d-stored-views.patch) |
| 0454 | Medium | [Normalize nonpositive Oculars CCD resolutions](reports/0454-normalize-nonpositive-ccd-resolutions.md) | [patch](patches/0454-normalize-nonpositive-ccd-resolutions.patch) |
| 0455 | Medium | [Interpolate observer longitude across the antimeridian](reports/0455-fix-observer-antimeridian-interpolation.md) | [patch](patches/0455-fix-observer-antimeridian-interpolation.patch) |
| 0456 | Low | [Report invalid AAVSO query selections](reports/0456-fix-aavso-query-validation-state.md) | [patch](patches/0456-fix-aavso-query-validation-state.patch) |
| 0457 | Medium | [Abort HiPS allsky replies on survey removal](reports/0457-abort-hips-allsky-replies-on-removal.md) | [patch](patches/0457-abort-hips-allsky-replies-on-removal.patch) |
| 0458 | Medium | [Clear failed Scenery3d loading state](reports/0458-clear-failed-scenery3d-load-state.md) | [patch](patches/0458-clear-failed-scenery3d-load-state.patch) |
| 0459 | Medium | [Parse quoted fields in satellite CSV files](reports/0459-parse-quoted-fields-in-satellite-csv.md) | [patch](patches/0459-parse-quoted-fields-in-satellite-csv.patch) |
| 0460 | Low | [Reject zero directions in the Mollweide projection](reports/0460-reject-zero-mollweide-directions.md) | [patch](patches/0460-reject-zero-mollweide-directions.patch) |
| 0461 | Low | [Ignore duplicate satellite update sources](reports/0461-ignore-duplicate-satellite-update-sources.md) | [patch](patches/0461-ignore-duplicate-satellite-update-sources.patch) |
| 0462 | Low | [Validate RemoteSync port values](reports/0462-validate-remote-sync-ports.md) | [patch](patches/0462-validate-remote-sync-ports.patch) |
| 0463 | Medium | [Reject nonpositive MPCORB mean motion](reports/0463-reject-nonpositive-mpcorb-motion.md) | [patch](patches/0463-reject-nonpositive-mpcorb-motion.patch) |
| 0464 | Low | [Time out stalled Astrometry requests](reports/0464-timeout-astrometry-requests.md) | [patch](patches/0464-timeout-astrometry-requests.patch) |
| 0465 | Medium | [Limit annual observability events to the current year](reports/0465-limit-observability-events-to-year.md) | [patch](patches/0465-limit-observability-events-to-year.patch) |
| 0466 | Low | [Reuse the separate dialog night cover](reports/0466-reuse-separate-dialog-night-cover.md) | [patch](patches/0466-reuse-separate-dialog-night-cover.patch) |
| 0467 | Low | [Time out stalled aircraft requests](reports/0467-timeout-aircraft-requests.md) | [patch](patches/0467-timeout-aircraft-requests.patch) |
| 0468 | Low | [Clear satellite details when selection is empty](reports/0468-clear-satellite-details-without-selection.md) | [patch](patches/0468-clear-satellite-details-without-selection.patch) |
| 0469 | Low | [Sanitize spherical mirror viewport settings](reports/0469-sanitize-spheric-mirror-viewport-settings.md) | [patch](patches/0469-sanitize-spheric-mirror-viewport-settings.patch) |
| 0470 | Low | [Validate the VTS server port](reports/0470-validate-vts-server-port.md) | [patch](patches/0470-validate-vts-server-port.patch) |
| 0471 | Low | [Sanitize viewport offsets](reports/0471-sanitize-viewport-offsets.md) | [patch](patches/0471-sanitize-viewport-offsets.patch) |
| 0472 | Low | [Validate astronomical effect factors](reports/0472-validate-astronomical-effect-factors.md) | [patch](patches/0472-validate-astronomical-effect-factors.patch) |
| 0473 | Low | [Reject non-finite FOV inputs](reports/0473-reject-nonfinite-fov-inputs.md) | [patch](patches/0473-reject-nonfinite-fov-inputs.patch) |
| 0474 | Low | [Validate star display scales](reports/0474-validate-star-display-scales.md) | [patch](patches/0474-validate-star-display-scales.patch) |
| 0475 | Low | [Validate the screen button scale](reports/0475-validate-screen-button-scale.md) | [patch](patches/0475-validate-screen-button-scale.patch) |
| 0476 | Low | [Validate custom Delta-T inputs](reports/0476-validate-custom-delta-t-inputs.md) | [patch](patches/0476-validate-custom-delta-t-inputs.patch) |
| 0477 | Low | [Reject non-finite Mosaic Camera settings](reports/0477-reject-nonfinite-mosaic-camera-settings.md) | [patch](patches/0477-reject-nonfinite-mosaic-camera-settings.patch) |
| 0478 | Low | [Remove the duplicate network test target](reports/0478-remove-duplicate-network-test-target.md) | [patch](patches/0478-remove-duplicate-network-test-target.patch) |
| 0479 | Low | [Validate viewport stretch settings](reports/0479-validate-viewport-stretch-settings.md) | [patch](patches/0479-validate-viewport-stretch-settings.patch) |
| 0480 | Low | [Time out stalled exoplanet downloads](reports/0480-time-out-stalled-exoplanet-downloads.md) | [patch](patches/0480-time-out-stalled-exoplanet-downloads.patch) |
| 0481 | Low | [Time out stalled catalogue updates](reports/0481-time-out-stalled-catalogue-updates.md) | [patch](patches/0481-time-out-stalled-catalogue-updates.patch) |
| 0482 | Low | [Reject circular Solar System parents](reports/0482-reject-circular-solar-system-parents.md) | [patch](patches/0482-reject-circular-solar-system-parents.patch) |
| 0483 | Low | [Validate navigation speed settings](reports/0483-validate-navigation-speed-settings.md) | [patch](patches/0483-validate-navigation-speed-settings.patch) |
| 0484 | Low | [Time out release checks](reports/0484-time-out-release-checks.md) | [patch](patches/0484-time-out-release-checks.patch) |
| 0485 | Low | [Keep the mirror mesh valid at short heights](reports/0485-keep-mirror-mesh-valid-at-short-heights.md) | [patch](patches/0485-keep-mirror-mesh-valid-at-short-heights.patch) |
| 0486 | Low | [Time out remote JSON descriptors](reports/0486-time-out-remote-json-descriptors.md) | [patch](patches/0486-time-out-remote-json-descriptors.patch) |
| 0487 | Low | [Validate viewport geometry settings](reports/0487-validate-viewport-geometry-settings.md) | [patch](patches/0487-validate-viewport-geometry-settings.patch) |
| 0488 | Low | [Keep the mirror mesh valid at narrow widths](reports/0488-keep-mirror-mesh-valid-at-narrow-widths.md) | [patch](patches/0488-keep-mirror-mesh-valid-at-narrow-widths.patch) |
| 0489 | Low | [Constrain NebulaTextures image deletion](reports/0489-constrain-nebula-texture-image-deletion.md) | [patch](patches/0489-constrain-nebula-texture-image-deletion.patch) |
| 0490 | Low | [Bound sky culture Mercator latitudes](reports/0490-bound-sky-culture-mercator-latitudes.md) | [patch](patches/0490-bound-sky-culture-mercator-latitudes.patch) |
| 0491 | Medium | [Preserve RemoteSync observer transit](reports/0491-preserve-remotesync-observer-transit.md) | [patch](patches/0491-preserve-remotesync-observer-transit.patch) |
| 0492 | Low | [Restart RemoteSync transit on target changes](reports/0492-restart-remotesync-transit-on-target-change.md) | [patch](patches/0492-restart-remotesync-transit-on-target-change.patch) |
| 0493 | Low | [Retarget ScreenImage scale animations smoothly](reports/0493-retarget-screen-image-scale-animations.md) | [patch](patches/0493-retarget-screen-image-scale-animations.patch) |
| 0494 | Low | [Validate landscape counts before narrowing](reports/0494-validate-landscape-counts-before-narrowing.md) | [patch](patches/0494-validate-landscape-counts-before-narrowing.patch) |
| 0495 | Medium | [Guard Oculus resource cleanup](reports/0495-guard-oculus-resource-cleanup.md) | [patch](patches/0495-guard-oculus-resource-cleanup.patch) |
| 0496 | Medium | [Parse unnamed two-line element sets](reports/0496-parse-unnamed-two-line-elements.md) | [patch](patches/0496-parse-unnamed-two-line-elements.patch) |
| 0497 | Medium | [Handle Oculus initialization failures](reports/0497-handle-oculus-initialization-failures.md) | [patch](patches/0497-handle-oculus-initialization-failures.patch) |
| 0498 | Low | [Prioritize exact object search matches](reports/0498-prioritize-exact-object-search-matches.md) | [patch](patches/0498-prioritize-exact-object-search-matches.patch) |
| 0499 | Low | [Time out stalled MPC imports](reports/0499-time-out-stalled-mpc-imports.md) | [patch](patches/0499-time-out-stalled-mpc-imports.patch) |
| 0500 | Low | [Normalize SIMBAD query limits](reports/0500-normalize-simbad-query-limits.md) | [patch](patches/0500-normalize-simbad-query-limits.patch) |
</details>

<details>
<summary>0501–0550</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0501 | Low | [Reject invalid mouse unprojection results](reports/0501-reject-invalid-mouse-unprojection.md) | [patch](patches/0501-reject-invalid-mouse-unprojection.patch) |
| 0502 | Low | [Use HIP designations for unnamed stars in Online Queries](reports/0502-fallback-to-hip-name-in-online-queries.md) | [patch](patches/0502-fallback-to-hip-name-in-online-queries.patch) |
| 0503 | Medium | [Reject empty observing-list maps](reports/0503-reject-empty-observing-lists.md) | [patch](patches/0503-reject-empty-observing-lists.patch) |
| 0504 | Low | [Refresh planet HiPS attachments](reports/0504-refresh-planet-hips-attachments.md) | [patch](patches/0504-refresh-planet-hips-attachments.patch) |
| 0505 | Medium | [Parse GCVS records with missing ephemeris fields](reports/0505-parse-gcvs-records-with-missing-ephemerides.md) | [patch](patches/0505-parse-gcvs-records-with-missing-ephemerides.patch) |
| 0506 | Low | [Preserve ephemeris selection reset](reports/0506-preserve-ephemeris-selection-reset.md) | [patch](patches/0506-preserve-ephemeris-selection-reset.patch) |
| 0507 | Medium | [Supersede deferred Alpaca aborts with newer slews](reports/0507-supersede-deferred-alpaca-aborts.md) | [patch](patches/0507-supersede-deferred-alpaca-aborts.patch) |
| 0508 | Low | [Reapply sky culture filters after refresh](reports/0508-reapply-sky-culture-filter-after-refresh.md) | [patch](patches/0508-reapply-sky-culture-filter-after-refresh.patch) |
| 0509 | High | [Guard empty script selection during retranslation](reports/0509-guard-empty-script-selection.md) | [patch](patches/0509-guard-empty-script-selection.patch) |
| 0510 | Medium | [Reject stale aircraft replies after query changes](reports/0510-reject-stale-aircraft-replies.md) | [patch](patches/0510-reject-stale-aircraft-replies.patch) |
| 0511 | Low | [Hide unknown WDS position angles](reports/0511-hide-unknown-wds-position-angle.md) | [patch](patches/0511-hide-unknown-wds-position-angle.patch) |
| 0512 | High | [Preserve WUT category after retranslation](reports/0512-preserve-wut-category-after-retranslation.md) | [patch](patches/0512-preserve-wut-category-after-retranslation.patch) |
| 0513 | Low | [Reapply sky culture filters after list rebuild](reports/0513-reapply-sky-culture-filter-after-list-rebuild.md) | [patch](patches/0513-reapply-sky-culture-filter-after-list-rebuild.patch) |
| 0514 | Medium | [Reject invalid sky image polygons](reports/0514-reject-invalid-sky-image-polygons.md) | [patch](patches/0514-reject-invalid-sky-image-polygons.patch) |
| 0515 | Medium | [Fix sky culture merge indexing](reports/0515-fix-sky-culture-merge-indexing.md) | [patch](patches/0515-fix-sky-culture-merge-indexing.patch) |
| 0516 | Low | [Retranslate the Time Navigator planetary tab](reports/0516-retranslate-time-navigator-planetary-tab.md) | [patch](patches/0516-retranslate-time-navigator-planetary-tab.patch) |
| 0517 | Medium | [Link the VTS plugin Qt dependencies](reports/0517-link-vts-qt-dependencies.md) | [patch](patches/0517-link-vts-qt-dependencies.patch) |
| 0518 | Low | [Apply VTS time commands atomically](reports/0518-apply-vts-time-commands-atomically.md) | [patch](patches/0518-apply-vts-time-commands-atomically.patch) |
| 0519 | Low | [Recalculate rise and set times after timezone changes](reports/0519-recalculate-rise-set-times-after-timezone-changes.md) | [patch](patches/0519-recalculate-rise-set-times-after-timezone-changes.patch) |
| 0520 | Low | [Time out stalled satellite catalogue downloads](reports/0520-time-out-stalled-satellite-catalogue-downloads.md) | [patch](patches/0520-time-out-stalled-satellite-catalogue-downloads.patch) |
| 0521 | Low | [Time out stalled HiPS source catalogue requests](reports/0521-time-out-stalled-hips-source-catalogue-requests.md) | [patch](patches/0521-time-out-stalled-hips-source-catalogue-requests.patch) |
| 0522 | Low | [Reject partial RemoteSync time updates](reports/0522-reject-partial-remotesync-time-updates.md) | [patch](patches/0522-reject-partial-remotesync-time-updates.patch) |
| 0523 | Low | [Time out stalled HiPS survey resource requests](reports/0523-time-out-stalled-hips-survey-resources.md) | [patch](patches/0523-time-out-stalled-hips-survey-resources.patch) |
| 0524 | Medium | [Reject invalid RemoteSync observer transit values](reports/0524-reject-invalid-remotesync-observer-transits.md) | [patch](patches/0524-reject-invalid-remotesync-observer-transits.patch) |
| 0525 | Low | [Reject out-of-range VTS time dates](reports/0525-reject-out-of-range-vts-time-dates.md) | [patch](patches/0525-reject-out-of-range-vts-time-dates.patch) |
| 0526 | Low | [Time out stalled remote textures](reports/0526-time-out-stalled-remote-textures.md) | [patch](patches/0526-time-out-stalled-remote-textures.patch) |
| 0527 | Medium | [Reject invalid MPC minor-planet orbits](reports/0527-reject-invalid-mpc-minor-planet-orbits.md) | [patch](patches/0527-reject-invalid-mpc-minor-planet-orbits.patch) |
| 0528 | Low | [Time out stalled HIP online queries](reports/0528-time-out-stalled-hip-online-queries.md) | [patch](patches/0528-time-out-stalled-hip-online-queries.patch) |
| 0529 | Low | [Wrap Observability sidereal-time differences](reports/0529-wrap-observability-sidereal-time-differences.md) | [patch](patches/0529-wrap-observability-sidereal-time-differences.patch) |
| 0530 | Low | [Guard zero vectors in map projections](reports/0530-guard-zero-vectors-in-map-projections.md) | [patch](patches/0530-guard-zero-vectors-in-map-projections.patch) |
| 0531 | Medium | [Clamp TUI calendar date adjustments](reports/0531-clamp-tui-calendar-date-adjustments.md) | [patch](patches/0531-clamp-tui-calendar-date-adjustments.patch) |
| 0532 | High | [Guard INDI coordinate vector access](reports/0532-guard-indi-coordinate-vectors.md) | [patch](patches/0532-guard-indi-coordinate-vectors.patch) |
| 0533 | Medium | [Clamp numeric TUI date edits](reports/0533-clamp-tui-numeric-date-edits.md) | [patch](patches/0533-clamp-tui-numeric-date-edits.patch) |
| 0534 | Medium | [Preserve special strings in INI roundtrips](reports/0534-preserve-special-ini-strings.md) | [patch](patches/0534-preserve-special-ini-strings.patch) |
| 0535 | Medium | [Delete failed RTS2 replies](reports/0535-delete-failed-rts2-replies.md) | [patch](patches/0535-delete-failed-rts2-replies.patch) |
| 0536 | Medium | [Preserve legacy INI marker values](reports/0536-preserve-legacy-ini-marker-values.md) | [patch](patches/0536-preserve-legacy-ini-marker-values.patch) |
| 0537 | Low | [Own plugin extension objects](reports/0537-own-plugin-extensions.md) | [patch](patches/0537-own-plugin-extensions.patch) |
| 0538 | Medium | [Time out stalled RTS2 requests](reports/0538-time-out-stalled-rts2-requests.md) | [patch](patches/0538-time-out-stalled-rts2-requests.patch) |
| 0539 | Low | [Handle polar horizon degeneracy](reports/0539-handle-polar-horizon-degeneracy.md) | [patch](patches/0539-handle-polar-horizon-degeneracy.patch) |
| 0540 | Medium | [Reject unavailable rise and set events](reports/0540-reject-unavailable-rise-set-events.md) | [patch](patches/0540-reject-unavailable-rise-set-events.patch) |
| 0541 | Low | [Disconnect cancelled plate-solver replies](reports/0541-disconnect-cancelled-plate-solver-replies.md) | [patch](patches/0541-disconnect-cancelled-plate-solver-replies.patch) |
| 0542 | Medium | [Make Scenery3d scene cancellation atomic](reports/0542-make-scenery3d-cancellation-atomic.md) | [patch](patches/0542-make-scenery3d-cancellation-atomic.patch) |
| 0543 | Medium | [Unregister module properties on unload](reports/0543-unregister-module-properties.md) | [patch](patches/0543-unregister-module-properties.patch) |
| 0544 | Low | [Time out stalled star-catalog downloads](reports/0544-time-out-stalled-star-catalog-downloads.md) | [patch](patches/0544-time-out-stalled-star-catalog-downloads.patch) |
| 0545 | Medium | [Reject incomplete landscape archive installations](reports/0545-reject-incomplete-landscape-archive-installations.md) | [patch](patches/0545-reject-incomplete-landscape-archive-installations.patch) |
| 0546 | Low | [Make MeteorShowers toolbar settings idempotent](reports/0546-make-meteor-shower-toolbar-settings-idempotent.md) | [patch](patches/0546-make-meteor-shower-toolbar-settings-idempotent.patch) |
| 0547 | Low | [Time out stalled IP geolocation lookups](reports/0547-time-out-stalled-ip-geolocation-lookups.md) | [patch](patches/0547-time-out-stalled-ip-geolocation-lookups.patch) |
| 0548 | Low | [Delete audio players when the manager is destroyed](reports/0548-delete-audio-players-on-manager-destruction.md) | [patch](patches/0548-delete-audio-players-on-manager-destruction.patch) |
| 0549 | Medium | [Reject invalid binary DSO coordinates](reports/0549-reject-invalid-binary-dso-coordinates.md) | [patch](patches/0549-reject-invalid-binary-dso-coordinates.patch) |
| 0550 | Low | [Reject unusable asteroid mean motions](reports/0550-reject-unusable-asteroid-mean-motions.md) | [patch](patches/0550-reject-unusable-asteroid-mean-motions.patch) |
</details>

<details>
<summary>0551–0564</summary>

| ID | Severity | Report | Patch |
| --- | --- | --- | --- |
| 0551 | Low | [Check Sky Culture Maker archive writes](reports/0551-check-sky-culture-archive-entry-writes.md) | [patch](patches/0551-check-sky-culture-archive-entry-writes.patch) |
| 0552 | Low | [Time out satellite import dialog downloads](reports/0552-time-out-satellite-import-dialog-downloads.md) | [patch](patches/0552-time-out-satellite-import-dialog-downloads.patch) |
| 0553 | Low | [Keep Mercator pole projection finite](reports/0553-keep-mercator-pole-projection-finite.md) | [patch](patches/0553-keep-mercator-pole-projection-finite.patch) |
| 0554 | Low | [Process STEL_OPTS before early options](reports/0554-process-stel-opts-before-early-options.md) | [patch](patches/0554-process-stel-opts-before-early-options.patch) |
| 0555 | Low | [Handle empty Remote Control service responses](reports/0555-handle-empty-remote-control-responses.md) | [patch](patches/0555-handle-empty-remote-control-responses.patch) |
| 0556 | High | [Atomically update imported solar system objects](reports/0556-atomically-update-solar-system-imports.md) | [patch](patches/0556-atomically-update-solar-system-imports.patch) |
| 0557 | Medium | [Reject mismatched TLE satellite IDs](reports/0557-reject-mismatched-tle-satellite-ids.md) | [patch](patches/0557-reject-mismatched-tle-satellite-ids.patch) |
| 0558 | Medium | [Avoid duplicate Time Navigator button registration](reports/0558-avoid-duplicate-time-navigator-button-registration.md) | [patch](patches/0558-avoid-duplicate-time-navigator-button-registration.patch) |
| 0559 | Low | [Reapply toolbar visibility after restoring defaults](reports/0559-reapply-toolbar-visibility-after-restore.md) | [patch](patches/0559-reapply-toolbar-visibility-after-restore.patch) |
| 0560 | Low | [Fall back for invalid spherical mirror image distance](reports/0560-fallback-for-invalid-spheric-mirror-image-distance.md) | [patch](patches/0560-fallback-for-invalid-spheric-mirror-image-distance.patch) |
| 0561 | Low | [Fall back for tiny spherical mirror image distances](reports/0561-fallback-for-tiny-spheric-mirror-image-distance.md) | [patch](patches/0561-fallback-for-tiny-spheric-mirror-image-distance.patch) |
| 0562 | Medium | [Handle empty sky culture descriptions](reports/0562-handle-empty-sky-culture-descriptions.md) | [patch](patches/0562-handle-empty-sky-culture-descriptions.patch) |
| 0563 | Medium | [Bound the hyperbolic position solver](reports/0563-bound-hyperbolic-position-solver.md) | [patch](patches/0563-bound-hyperbolic-position-solver.patch) |
| 0564 | Low | [Remove unused update timers](reports/0564-remove-unused-update-timers.md) | [patch](patches/0564-remove-unused-update-timers.patch) |
</details>
