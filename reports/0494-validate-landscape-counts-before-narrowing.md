# Validate landscape counts before narrowing

**Severity: Low**

## Defect

Old style landscape counts are converted to unsigned short before validation. Large values such as nbside=65537 wrap to 1 and pass the side-repeat check. The side texture count can wrap in the same way, causing malformed landscape files to load with truncated data.

## Fix

Read side, repeat, and texture counts as unsigned long long values. Validate the side-repeat product and storage limits before converting accepted values to unsigned short.

## Validation

- Build targets testLandscapeOldStyle and stelMain — passed.
- Focused test testLandscapeOldStyle — 5 passed, 0 failed.
- Regression assertions cover side count overflow and texture count boundaries through and beyond 65535.
