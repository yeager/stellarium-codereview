# Hash large star catalogs safely

**Severity: Medium**

## Defect

The memory-mapped checksum path converted the catalog file size from `qint64` to `int` before hashing. Files larger than `INT_MAX` could therefore be hashed with a truncated length and rejected as corrupt. If memory mapping failed, the fallback path also used an unchecked allocation and did not handle read errors.

## Fix

Hash mapped data in chunks bounded by the hash API's length type. Check fallback buffer allocation and stop on read failure.

## Validation

Added a test that compares chunked hashing with a single-pass MD5 result. Built `stellarium` and `testStarCatalogRecords`; all 12 tests passed.
