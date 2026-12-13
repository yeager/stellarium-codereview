# Validate star catalog zone sizes

**Severity: High**

## Defect

The star catalog loader added each zone's unsigned star count into an unsigned total and cast each count to `int` without checking the range. Malformed counts could wrap the total or become negative zone sizes. The loader also allocated or mapped star records without first checking that their declared bytes remained in the file.

## Fix

Validate every zone count, the accumulated total, and the payload size before assigning zone sizes or allocating/mapping star records.

## Validation

Added tests for the per-zone signed limit, total-count overflow, and insufficient record bytes. Built `stellarium` and `testStarCatalogRecords`; all 11 tests in the executable passed.
