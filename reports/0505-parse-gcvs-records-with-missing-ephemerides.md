# Parse GCVS records with missing ephemeris fields

**Severity: Medium**

## Defect

The GCVS parser rejected records with blank epoch, period, or rising-time/eclipse-duration fields. The bundled catalog contains 49,992 data records; 38,439 have at least one of these fields blank. Those records were omitted from variable-star lookup even when their other fields were valid.

## Fix

Accept blank ephemeris fields and store `-99`, the existing missing-value sentinel. Continue rejecting non-empty values that are malformed or non-finite.

## Validation

- Build `testStarCatalogRecords` — passed.
- `testStarCatalogRecords` — passed.
- Catalog count used the bundled compressed `gcvs.cat` data after decompression.
