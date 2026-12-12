# Find exact matches beyond the initial result limit

## Defect

The default object-module matcher stopped scanning after collecting `maxNbItem` prefix matches. If an exact match appeared later in the module's object list, it was never promoted ahead of those matches.

## Change

When the initial scan reaches its limit without finding an exact match, scan the object list for a case-insensitive exact match before sorting and truncating.

## Verification

- A regression places an exact match after two prefix matches and requests two results. The exact match was absent before the fix and is first after it.
- Case-insensitive exact-match priority and both result-limit regressions pass.
- All 56 CTest tests pass.
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.

No screenshot is needed for this search ordering behavior.
