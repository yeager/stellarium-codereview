# Round-trip quoted LensDistortionEstimator CSV fields

**Severity: Low**

## Defect

The LensDistortionEstimator exported object names as raw comma-separated text and imported records by splitting each line at commas. A valid CSV field containing a comma or a quote was therefore exported ambiguously and imported as multiple or truncated fields. Quoted fields spanning lines were also read as separate records.

## Fix

Escape object-name fields during export and parse quoted CSV records during import, including escaped quotes and embedded line breaks. Reject malformed quoting before replacing the current point list.

## Validation

- `testLensDistortionCsv` covers quoted commas, escaped quotes, multiline fields, malformed quoting, and export/import escaping.
- `LensDistortionEstimator-static` builds successfully with Qt 6.11.2.
- `testLensDistortionCsv` passes: 6 checks, 0 failures.
