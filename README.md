# Stellarium source-code review

176 proposed fixes for Stellarium, each supplied as a patch and a separate report. No pull requests or issues have been opened upstream.

Base: [`fbc3442a02e3bf33df6fccb0284cd010814b2058`](https://github.com/Stellarium/stellarium/commit/fbc3442a02e3bf33df6fccb0284cd010814b2058). Reviewed through 2026-12-12. Constellation texts are out of scope.

Swedish localization findings are documented in the [language review report](reports/swedish-language-review-2026-12.md), including every corrected string in the reviewed set.

The cumulative series builds with Qt 6.11.2 and GCC 15.3.0 on Ubuntu 26.10. All 60 CTest tests pass. Additional checks and their limits are recorded in the corresponding reports. Selected dialog changes have before-and-after screenshots; rendering has not been audited comprehensively.

Apply patches in numeric order. [TESTING.md](TESTING.md) contains setup and reproduction commands. [manifest.json](manifest.json) records patch checksums, affected files and report paths; [series](series) lists the application order. [Evidence](evidence/) contains sanitized test output, not complete application logs.

| Patch | Report | Patch file |
| --- | --- | --- |
| 0001 | [Validate the navigation arrow scale](reports/0001-oculars-validate-arrow-scale.md) | [diff](patches/0001-oculars-validate-arrow-scale.patch) |
| 0002 | [Validate saved instrument indices](reports/0002-oculars-validate-saved-instrument-indices.md) | [diff](patches/0002-oculars-validate-saved-instrument-indices.patch) |
| 0003 | [Fix instrument navigation and eyepiece selection](reports/0003-oculars-safe-instrument-navigation.md) | [diff](patches/0003-oculars-safe-instrument-navigation.patch) |
| 0004 | [Guard rotation without a camera](reports/0004-oculars-guard-rotation-without-camera.md) | [diff](patches/0004-oculars-guard-rotation-without-camera.patch) |
| 0005 | [Handle panel updates without a telescope](reports/0005-oculars-panel-without-telescope.md) | [diff](patches/0005-oculars-panel-without-telescope.patch) |
| 0006 | [Preserve state on repeated CCD toggle requests](reports/0006-oculars-preserve-state-on-repeated-ccd-toggle.md) | [diff](patches/0006-oculars-preserve-state-on-repeated-ccd-toggle.patch) |
| 0007 | [Normalize rotations spanning multiple turns](reports/0007-oculars-normalize-multiple-turn-rotations.md) | [diff](patches/0007-oculars-normalize-multiple-turn-rotations.patch) |
| 0008 | [Preserve state on repeated eyepiece toggle requests](reports/0008-oculars-preserve-state-on-repeated-eyepiece-toggle.md) | [diff](patches/0008-oculars-preserve-state-on-repeated-eyepiece-toggle.patch) |
| 0009 | [Handle coincident circles with equal radii](reports/0009-core-handle-coincident-equal-circles.md) | [diff](patches/0009-core-handle-coincident-equal-circles.patch) |
| 0010 | [Compare numeric version segments](reports/0010-core-compare-numeric-version-segments.md) | [diff](patches/0010-core-compare-numeric-version-segments.patch) |
| 0011 | [Convert negative Julian days to valid clock times](reports/0011-core-normalize-negative-julian-time.md) | [diff](patches/0011-core-normalize-negative-julian-time.patch) |
| 0012 | [Normalize the month before rolling days](reports/0012-core-normalize-month-before-day-rollover.md) | [diff](patches/0012-core-normalize-month-before-day-rollover.patch) |
| 0013 | [Sort numeric prefixes before suffixes](reports/0013-core-sort-numeric-prefixes-before-suffixes.md) | [diff](patches/0013-core-sort-numeric-prefixes-before-suffixes.patch) |
| 0014 | [Compare numeric runs without integer conversion](reports/0014-core-compare-numeric-runs-without-integer-overflow.md) | [diff](patches/0014-core-compare-numeric-runs-without-integer-overflow.patch) |
| 0015 | [Preserve Qt's calendar when converting Julian days](reports/0015-core-preserve-qt-calendar-in-julian-day-conversion.md) | [diff](patches/0015-core-preserve-qt-calendar-in-julian-day-conversion.patch) |
| 0016 | [Carry rounded seconds in adaptive hour labels](reports/0016-core-carry-rounded-adaptive-hour-labels.md) | [diff](patches/0016-core-carry-rounded-adaptive-hour-labels.patch) |
| 0017 | [Preserve hundredths in adaptive degree labels](reports/0017-core-preserve-adaptive-degree-label-precision.md) | [diff](patches/0017-core-preserve-adaptive-degree-label-precision.patch) |
| 0018 | [Validate Pointer Coordinates custom positions](reports/0018-pointer-coordinates-validate-custom-position.md) | [diff](patches/0018-pointer-coordinates-validate-custom-position.patch) |
| 0019 | [Initialize Mosaic Camera visibility flags](reports/0019-mosaic-camera-initialize-visibility-flags.md) | [diff](patches/0019-mosaic-camera-initialize-visibility-flags.patch) |
| 0020 | [Handle empty Mosaic Camera lists](reports/0020-mosaic-camera-handle-empty-camera-lists.md) | [diff](patches/0020-mosaic-camera-handle-empty-camera-lists.patch) |
| 0021 | [Replace a stale saved Mosaic Camera selection](reports/0021-mosaic-camera-replace-stale-saved-selection.md) | [diff](patches/0021-mosaic-camera-replace-stale-saved-selection.patch) |
| 0022 | [Apply Mosaic Camera defaults immediately](reports/0022-mosaic-camera-apply-restored-settings-immediately.md) | [diff](patches/0022-mosaic-camera-apply-restored-settings-immediately.patch) |
| 0023 | [Preserve the selected camera when populating the dialog](reports/0023-mosaic-camera-preserve-selection-when-populating-dialog.md) | [diff](patches/0023-mosaic-camera-preserve-selection-when-populating-dialog.patch) |
| 0024 | [Guard dialog updates while replacing the camera list](reports/0024-mosaic-camera-guard-dialog-updates-during-list-replacement.md) | [diff](patches/0024-mosaic-camera-guard-dialog-updates-during-list-replacement.patch) |
| 0025 | [Refresh the camera dialog when shown](reports/0025-mosaic-camera-refresh-dialog-when-shown.md) | [diff](patches/0025-mosaic-camera-refresh-dialog-when-shown.patch) |
| 0026 | [Trim coordinate input before parsing](reports/0026-core-trim-coordinate-input-before-parsing.md) | [diff](patches/0026-core-trim-coordinate-input-before-parsing.patch) |

| 0027 | [Refresh Time Navigator controls after restoring defaults](reports/0027-time-navigator-refresh-controls-after-restoring-defaults.md) | [diff](patches/0027-time-navigator-refresh-controls-after-restoring-defaults.patch) |

| 0028 | [Reject malformed object module identifiers](reports/0028-core-reject-malformed-object-module-ids.md) | [diff](patches/0028-core-reject-malformed-object-module-ids.patch) |

| 0029 | [Clamp the location distance cosine](reports/0029-core-clamp-location-angular-distance.md) | [diff](patches/0029-core-clamp-location-angular-distance.patch) |

| 0030 | [Return zero kilometers for identical coordinates](reports/0030-core-zero-distance-kilometers.md) | [diff](patches/0030-core-zero-distance-kilometers.patch) |

| 0031 | [Use haversine for nearby location distances](reports/0031-core-use-haversine-for-nearby-locations.md) | [diff](patches/0031-core-use-haversine-for-nearby-locations.patch) |

| 0032 | [Handle coincident zero-radius spherical caps](reports/0032-core-handle-coincident-point-caps.md) | [diff](patches/0032-core-handle-coincident-point-caps.patch) |

| 0033 | [Skip malformed country records](reports/0033-core-skip-malformed-country-records.md) | [diff](patches/0033-core-skip-malformed-country-records.patch) |

| 0034 | [Skip malformed region records](reports/0034-core-skip-malformed-region-records.md) | [diff](patches/0034-core-skip-malformed-region-records.patch) |

| 0035 | [Preserve the location list when saving fails](reports/0035-core-preserve-location-list-on-save-failure.md) | [diff](patches/0035-core-preserve-location-list-on-save-failure.patch) |

| 0036 | [Preserve the location list when deletion fails](reports/0036-core-preserve-location-list-on-delete-failure.md) | [diff](patches/0036-core-preserve-location-list-on-delete-failure.patch) |

| 0037 | [Recheck save eligibility after clearing a location name](reports/0037-gui-recheck-location-after-clearing-name.md) | [diff](patches/0037-gui-recheck-location-after-clearing-name.patch) |

| 0038 | [Reject invalid ISO date and time fields](reports/0038-core-reject-invalid-iso-dates.md) | [diff](patches/0038-core-reject-invalid-iso-dates.patch) |

| 0039 | [Use index counts for indexed vertex arrays](reports/0039-core-use-index-count-for-vertex-arrays.md) | [diff](patches/0039-core-use-index-count-for-vertex-arrays.patch) |

| 0048 | [Preserve discoverer names in comet cross-reference records](reports/0048-solar-system-editor-preserve-comet-discoverer-field.md) | [diff](patches/0048-solar-system-editor-preserve-comet-discoverer-field.patch) |

| 0049 | [Reject invalid packed comet designations](reports/0049-solar-system-editor-reject-invalid-comet-designation.md) | [diff](patches/0049-solar-system-editor-reject-invalid-comet-designation.patch) |
| 0050 | [Handle incomplete Iridium TLE names](reports/0050-satellites-handle-incomplete-iridium-name.md) | [diff](patches/0050-satellites-handle-incomplete-iridium-name.patch) |
| 0051 | [Reject meteor-shower records with no activity periods](reports/0051-meteor-showers-reject-empty-activity-list.md) | [diff](patches/0051-meteor-showers-reject-empty-activity-list.patch) |
| 0052 | [Validate DSO catalog records before conversion](reports/0052-nebula-catalog-validate-record-shape.md) | [diff](patches/0052-nebula-catalog-validate-record-shape.patch) |
| 0053 | [Reject incomplete spherical PATH contours](reports/0053-core-reject-incomplete-spherical-paths.md) | [diff](patches/0053-core-reject-incomplete-spherical-paths.patch) |
| 0054 | [Validate spherical region operator arguments](reports/0054-core-validate-spherical-region-arguments.md) | [diff](patches/0054-core-validate-spherical-region-arguments.patch) |
| 0055 | [Reject short serialized location lines](reports/0055-core-reject-short-location-lines.md) | [diff](patches/0055-core-reject-short-location-lines.patch) |
| 0056 | [Skip malformed ISO 639 language records](reports/0056-core-skip-malformed-iso-language-records.md) | [diff](patches/0056-core-skip-malformed-iso-language-records.patch) |
| 0057 | [Guard malformed anonymous comet names](reports/0057-solar-system-editor-guard-anonymous-comet-name.md) | [diff](patches/0057-solar-system-editor-guard-anonymous-comet-name.patch) |
| 0058 | [Validate old-style landscape configuration](reports/0058-core-validate-old-style-landscape-configuration.md) | [diff](patches/0058-core-validate-old-style-landscape-configuration.patch) |
| 0059 | [Ignore Enter on an empty text UI enum](reports/0059-tui-ignore-enter-for-empty-enum.md) | [diff](patches/0059-tui-ignore-enter-for-empty-enum.patch) |
| 0060 | [Validate the default satellite hint color](reports/0060-satellites-validate-default-hint-color.md) | [diff](patches/0060-satellites-validate-default-hint-color.patch) |

## License

The patches modify Stellarium source code under its upstream license terms. See [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE).
| 0040 | [Reject invalid binary-orbit records before storing](reports/0040-core-reject-invalid-binary-orbit-records.md) | [diff](patches/0040-core-reject-invalid-binary-orbit-records.patch) |
| 0041 | [Validate WDS records before accessing fields](reports/0041-core-validate-wds-records-before-access.md) | [diff](patches/0041-core-validate-wds-records-before-access.patch) |

| 0042 | [Validate GCVS records before accessing fields](reports/0042-core-validate-gcvs-records-before-access.md) | [diff](patches/0042-core-validate-gcvs-records-before-access.patch) |

| 0043 | [Validate DSO discovery records before field access](reports/0043-core-validate-dso-discovery-records.md) | [diff](patches/0043-core-validate-dso-discovery-records.patch) |

| 0044 | [Handle empty location roles](reports/0044-core-handle-empty-location-role.md) | [diff](patches/0044-core-handle-empty-location-role.patch) |

| 0045 | [Handle empty Exoplanets chart data](reports/0045-exoplanets-handle-empty-chart-data.md) | [diff](patches/0045-exoplanets-handle-empty-chart-data.patch) |

| 0046 | [Validate minor-planet discovery records](reports/0046-solar-system-editor-validate-discovery-records.md) | [diff](patches/0046-solar-system-editor-validate-discovery-records.patch) |

| 0047 | [Validate packed permanent minor-planet number length](reports/0047-solar-system-editor-validate-packed-number-length.md) | [diff](patches/0047-solar-system-editor-validate-packed-number-length.patch) |
| 0061 | [Skip malformed satellite extra-data lines](reports/0061-satellites-skip-malformed-extra-data-lines.md) | [diff](patches/0061-satellites-skip-malformed-extra-data-lines.patch) |
| 0062 | [Validate HiPS image polygon coordinates](reports/0062-core-validate-sky-image-polygon-coordinates.md) | [diff](patches/0062-core-validate-sky-image-polygon-coordinates.patch) |
| 0063 | [Check RA and Dec conversions independently](reports/0063-core-check-ra-and-dec-conversions-independently.md) | [diff](patches/0063-core-check-ra-and-dec-conversions-independently.patch) |
| 0064 | [Check texture coordinate conversions independently](reports/0064-core-check-texture-coordinate-conversions-independently.md) | [diff](patches/0064-core-check-texture-coordinate-conversions-independently.patch) |
| 0065 | [Reject invalid serialized location coordinates](reports/0065-core-reject-invalid-location-coordinates.md) | [diff](patches/0065-core-reject-invalid-location-coordinates.patch) |
| 0066 | [Handle empty Mosaic Camera polygon-set files](reports/0066-mosaic-camera-handle-empty-polygon-set-files.md) | [diff](patches/0066-mosaic-camera-handle-empty-polygon-set-files.patch) |
| 0067 | [Preserve fractional TUI values when negating](reports/0067-tui-preserve-float-values-when-negating.md) | [diff](patches/0067-tui-preserve-float-values-when-negating.patch) |
| 0068 | [Validate coordinates in Remote Control location updates](reports/0068-remotectrl-validate-location-coordinates.md) | [diff](patches/0068-remotectrl-validate-location-coordinates.patch) |
| 0069 | [Reject non-finite FOV values in Remote Control](reports/0069-remotectrl-reject-nonfinite-fov.md) | [diff](patches/0069-remotectrl-reject-nonfinite-fov.patch) |
| 0070 | [Reject malformed GCVS field values](reports/0070-starmgr-reject-malformed-gcvs-values.md) | [diff](patches/0070-starmgr-reject-malformed-gcvs-values.patch) |
| 0071 | [Validate Remote Control nearby-search parameters](reports/0071-remotectrl-validate-nearby-search.md) | [diff](patches/0071-remotectrl-validate-nearby-search.patch) |
| 0072 | [Refine asymmetric lunar distance extrema](reports/0072-timenavigator-refine-asymmetric-moon-extrema.md) | [diff](patches/0072-timenavigator-refine-asymmetric-moon-extrema.patch) |
| 0073 | [Correct Earth perihelion and aphelion estimates](reports/0073-timenavigator-correct-earth-orbital-points.md) | [diff](patches/0073-timenavigator-correct-earth-orbital-points.patch) |
| 0074 | [Fix spherical cap and convex polygon intersection](reports/0074-core-fix-spherical-cap-polygon-intersection.md) | [diff](patches/0074-core-fix-spherical-cap-polygon-intersection.patch) |
| 0075 | [Guard spherical mirror tangent derivatives](reports/0075-core-guard-spherical-mirror-tangent-derivatives.md) | [diff](patches/0075-core-guard-spherical-mirror-tangent-derivatives.patch) |

| 0076 | [Bound sky-culture partition counts](reports/0076-core-bound-skyculture-partition-counts.md) | [diff](patches/0076-core-bound-skyculture-partition-counts.patch) |

| 0077 | [Reject invalid Nebula Textures centers](reports/0077-nebula-textures-reject-invalid-texture-centers.md) | [diff](patches/0077-nebula-textures-reject-invalid-texture-centers.patch) |

| 0078 | [Apply the HiPS tile-width default](reports/0078-core-default-hips-tile-width.md) | [diff](patches/0078-core-default-hips-tile-width.patch) |

| 0079 | [Respect the search length-sorting setting](reports/0079-search-respect-length-sorting-setting.md) | [diff](patches/0079-search-respect-length-sorting-setting.patch) |
| 0080 | [Scale movement durations once](reports/0080-core-scale-movement-duration-once.md) | [diff](patches/0080-core-scale-movement-duration-once.patch) |
| 0081 | [Honor object-selection removal](reports/0081-core-honor-object-selection-removal.md) | [diff](patches/0081-core-honor-object-selection-removal.patch) |
| 0082 | [Enforce the global object-search limit](reports/0082-core-enforce-global-object-search-limit.md) | [diff](patches/0082-core-enforce-global-object-search-limit.patch) |
| 0083 | [Count exact matches within the limit](reports/0083-core-count-exact-match-within-limit.md) | [diff](patches/0083-core-count-exact-match-within-limit.patch) |
| 0084 | [Prioritize case-insensitive exact matches](reports/0084-core-prioritize-case-insensitive-exact-matches.md) | [diff](patches/0084-core-prioritize-case-insensitive-exact-matches.patch) |
| 0085 | [Find exact search matches after the initial limit](reports/0085-core-find-exact-search-match-after-limit.md) | [diff](patches/0085-core-find-exact-search-match-after-limit.patch) |
| 0086 | [Handle empty Greek-name input](reports/0086-core-handle-empty-greek-name-input.md) | [diff](patches/0086-core-handle-empty-greek-name-input.patch) |
| 0087 | [Validate frame-rate settings](reports/0087-mainview-validate-frame-rate-settings.md) | [diff](patches/0087-mainview-validate-frame-rate-settings.patch) |
| 0088 | [Validate cursor-timeout values](reports/0088-mainview-validate-cursor-timeout.md) | [diff](patches/0088-mainview-validate-cursor-timeout.patch) |
| 0089 | [Validate screenshot DPI values](reports/0089-mainview-validate-screenshot-dpi.md) | [diff](patches/0089-mainview-validate-screenshot-dpi.patch) |
| 0090 | [Validate DSO size limits](reports/0090-nebula-validate-size-limits.md) | [diff](patches/0090-nebula-validate-size-limits.patch) |
| 0091 | [Validate DSO catalog numeric fields](reports/0091-nebula-validate-catalog-numeric-fields.md) | [diff](patches/0091-nebula-validate-catalog-numeric-fields.patch) |
| 0092 | [Reject non-finite binary-star orbital data](reports/0092-starmgr-reject-nonfinite-orbital-data.md) | [diff](patches/0092-starmgr-reject-nonfinite-orbital-data.patch) |
| 0093 | [Reject non-finite WDS measurements](reports/0093-starmgr-reject-nonfinite-wds-values.md) | [diff](patches/0093-starmgr-reject-nonfinite-wds-values.patch) |
| 0094 | [Check VTS time-command arguments before access](reports/0094-vts-check-time-command-arguments.md) | [diff](patches/0094-vts-check-time-command-arguments.patch) |

| 0095 | [Reject non-finite VTS time values](reports/0095-vts-reject-nonfinite-time-values.md) | [diff](patches/0095-vts-reject-nonfinite-time-values.patch) |

| 0096 | [Reject invalid location coordinate ranges](reports/0096-location-reject-invalid-coordinate-ranges.md) | [diff](patches/0096-location-reject-invalid-coordinate-ranges.patch) |

| 0097 | [Reject malformed DMS location input](reports/0097-location-reject-malformed-dms-input.md) | [diff](patches/0097-location-reject-malformed-dms-input.patch) |

| 0097 | [Reject malformed DMS location input](reports/0097-location-reject-malformed-dms-input.md) | [diff](patches/0097-location-reject-malformed-dms-input.patch) |

| 0097 | [Reject malformed DMS location input](reports/0097-location-reject-malformed-dms-input.md) | [diff](patches/0097-location-reject-malformed-dms-input.patch) |

| 0098 | [Reject out-of-range DMS components](reports/0098-location-reject-invalid-dms-components.md) | [diff](patches/0098-location-reject-invalid-dms-components.patch) |

| 0099 | [Reject trailing text in DMS conversion](reports/0099-core-reject-trailing-dms-text.md) | [diff](patches/0099-core-reject-trailing-dms-text.patch) |

| 0100 | [Reject non-finite spherical-region coordinates](reports/0100-core-reject-nonfinite-region-coordinates.md) | [diff](patches/0100-core-reject-nonfinite-region-coordinates.patch) |

| 0101 | [Reject out-of-range declination](reports/0101-core-reject-out-of-range-declination.md) | [diff](patches/0101-core-reject-out-of-range-declination.patch) |

| 0102 | [Reject non-finite spherical-region angles](reports/0102-core-reject-nonfinite-region-angles.md) | [diff](patches/0102-core-reject-nonfinite-region-angles.patch) |

| 0103 | [Reject non-finite sky-image tile data](reports/0103-core-reject-nonfinite-sky-tile-data.md) | [diff](patches/0103-core-reject-nonfinite-sky-tile-data.patch) |

| 0104 | [Validate sky-image tile birth dates](reports/0104-core-validate-sky-tile-birth-jd.md) | [diff](patches/0104-core-validate-sky-tile-birth-jd.patch) |

| 0105 | [Reject invalid spherical-cap apertures](reports/0105-core-reject-invalid-spherical-cap-apertures.md) | [diff](patches/0105-core-reject-invalid-spherical-cap-apertures.patch) |

| 0106 | [Reject unknown spherical-region operators](reports/0106-core-reject-unknown-spherical-region-operators.md) | [diff](patches/0106-core-reject-unknown-spherical-region-operators.patch) |

| 0107 | [Reject non-finite region texture coordinates](reports/0107-core-reject-nonfinite-region-texture-coordinates.md) | [diff](patches/0107-core-reject-nonfinite-region-texture-coordinates.patch) |

| 0108 | [Reject unsupported region operators on Qt 6](reports/0108-core-reject-unsupported-region-operators-on-qt6.md) | [diff](patches/0108-core-reject-unsupported-region-operators-on-qt6.patch) |

| 0109 | [Report catalogue download errors](reports/0109-report-catalog-download-errors.md) | [diff](patches/0109-report-catalog-download-errors.patch) |

| 0110 | [Preserve catalogues on invalid downloads](reports/0110-preserve-catalogues-on-invalid-downloads.md) | [diff](patches/0110-preserve-catalogues-on-invalid-downloads.patch) |

| 0111 | [Reject empty downloaded catalogues](reports/0111-reject-empty-downloaded-catalogues.md) | [diff](patches/0111-reject-empty-downloaded-catalogues.patch) |

| 0112 | [Recover MPC import after an empty download](reports/0112-recover-mpc-import-after-empty-download.md) | [diff](patches/0112-recover-mpc-import-after-empty-download.patch) |

| 0113 | [Recover MPC queries after empty results](reports/0113-recover-mpc-query-after-empty-results.md) | [diff](patches/0113-recover-mpc-query-after-empty-results.patch) |

| 0114 | [Limit MPC query redirects](reports/0114-limit-mpc-query-redirects.md) | [diff](patches/0114-limit-mpc-query-redirects.patch) |

| 0115 | [Reset MPC query timeout for each query](reports/0115-reset-mpc-query-timeout-for-each-query.md) | [diff](patches/0115-reset-mpc-query-timeout-for-each-query.patch) |

| 0116 | [Identify the ISS by catalog number](reports/0116-satellites-identify-iss-by-catalog-number.md) | [diff](patches/0116-satellites-identify-iss-by-catalog-number.patch) |

| 0117 | [Handle a zero quadratic distortion term](reports/0117-lens-distortion-handle-zero-quadratic-term.md) | [diff](patches/0117-lens-distortion-handle-zero-quadratic-term.patch) |

| 0118 | [Handle zero-constant quadratic roots](reports/0118-lens-distortion-handle-zero-constant-roots.md) | [diff](patches/0118-lens-distortion-handle-zero-constant-roots.patch) |

| 0119 | [Center the image rotation anchor on a pixel](reports/0119-lens-distortion-center-pixel-anchor.md) | [diff](patches/0119-lens-distortion-center-pixel-anchor.patch) |

| 0120 | [Handle the optical center in radial undistortion](reports/0120-lens-distortion-handle-optical-center.md) | [diff](patches/0120-lens-distortion-handle-optical-center.patch) |

| 0121 | [Reject invalid meteor shower ZHR activity](reports/0121-meteor-showers-reject-invalid-zhr-activity.md) | [diff](patches/0121-meteor-showers-reject-invalid-zhr-activity.patch) |

| 0160 | [Reject invalid Alpaca telescope coordinates](reports/0160-reject-invalid-alpaca-coordinates.md) | [diff](patches/0160-reject-invalid-alpaca-coordinates.patch) |

| 0161 | [Reject invalid stored telescope points](reports/0161-reject-invalid-stored-telescope-points.md) | [diff](patches/0161-reject-invalid-stored-telescope-points.patch) |
| 0162 | [Prevent Exoplanet update interval overflow](reports/0162-prevent-exoplanet-update-interval-overflow.md) | [diff](patches/0162-prevent-exoplanet-update-interval-overflow.patch) |
| 0163 | [Prevent Novae update interval overflow](reports/0163-prevent-novae-update-interval-overflow.md) | [diff](patches/0163-prevent-novae-update-interval-overflow.patch) |
| 0164 | [Fix satellite and meteor shower update schedules](reports/0164-fix-satellite-and-meteor-shower-schedules.md) | [diff](patches/0164-fix-satellite-and-meteor-shower-schedules.patch) |
| 0165 | [Prevent catalog update frequency overflow](reports/0165-prevent-catalog-update-frequency-overflow.md) | [diff](patches/0165-prevent-catalog-update-frequency-overflow.patch) |
| 0166 | [Fix network cache size overflow](reports/0166-fix-network-cache-size-overflow.md) | [diff](patches/0166-fix-network-cache-size-overflow.patch) |
| 0167 | [Bound TOAST survey grid levels](reports/0167-bound-toast-survey-grid-level.md) | [diff](patches/0167-bound-toast-survey-grid-level.patch) |
| 0168 | [Validate custom screenshot dimensions](reports/0168-validate-custom-screenshot-dimensions.md) | [diff](patches/0168-validate-custom-screenshot-dimensions.patch) |
| 0169 | [Bound RemoteSync message payloads](reports/0169-bound-remote-sync-message-payloads.md) | [diff](patches/0169-bound-remote-sync-message-payloads.patch) |
| 0170 | [Parse tabs in OBJ files](reports/0170-parse-tabs-in-obj-files.md) | [diff](patches/0170-parse-tabs-in-obj-files.patch) |
| 0171 | [Join continued OBJ lines](reports/0171-join-continued-obj-lines.md) | [diff](patches/0171-join-continued-obj-lines.patch) |
| 0172 | [Preserve equals signs in HiPS properties](reports/0172-preserve-equals-in-hips-properties.md) | [diff](patches/0172-preserve-equals-in-hips-properties.patch) |
| 0173 | [Parse tabs in HiPS format lists](reports/0173-parse-tabs-in-hips-formats.md) | [diff](patches/0173-parse-tabs-in-hips-formats.patch) |
| 0174 | [Parse tab-separated HiPS status values](reports/0174-parse-tab-separated-hips-status.md) | [diff](patches/0174-parse-tab-separated-hips-status.patch) |
| 0175 | [Bound conjunction search results](reports/0175-bound-conjunction-search-results.md) | [diff](patches/0175-bound-conjunction-search-results.patch) |
| 0176 | [Reject invalid mount modes](reports/0176-reject-invalid-mount-modes.md) | [diff](patches/0176-reject-invalid-mount-modes.patch) |
