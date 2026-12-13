# Handle invalid star catalog magnitude ranges

**Severity: Medium**

## Defect

The star catalog configuration accepts catalog entries without validating `magRange`. When an unchecked entry has a missing, empty, or malformed range, opening the configuration dialog calls `first()` and `last()` on the resulting list. An empty list triggers an assertion in debug builds and invalid access in release builds.

## Fix

Validate that the range contains two finite, ordered values before formatting it. Display `?` for an invalid range.

## Validation

Added coverage for valid and malformed ranges, including an empty range. Built `stelMain` and `testStarCatalogConfigParser`; all five tests passed.
