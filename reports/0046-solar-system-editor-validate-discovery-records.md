# Validate minor-planet discovery records

## Finding

`SolarSystemEditor::initMinorPlanetData()` reads three tab-separated fields without checking the field count. A truncated row can reach out-of-range access; the second-field-count regression triggered a Qt assertion in a debug-mode reproduction. The loader also accepted failed object-number conversions as number zero.

## Change

The loader now requires exactly three fields and a valid integer object number before storing a record. Malformed rows are skipped; the date and discoverer fields keep their existing trimming and empty-value behavior.

## Validation

- `testSolarSystemEditor testMinorPlanetDiscoveryRecords`: passed.
- Full CTest suite: 41/41 passed.
- Before-fix Qt debug-mode reproduction of a two-field row: assertion failure, exit status 134.
- Bundled compressed catalog: 895,910 data rows; all have three fields and a numeric object number.
