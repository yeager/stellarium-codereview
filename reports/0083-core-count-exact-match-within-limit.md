# Count exact matches within the result limit

## Defect

The default `StelObjectModule::listMatchingObjects()` prepended an exact match after collecting up to `maxNbItem` other matches. When both existed, it returned one more result than requested.

## Change

Reserve one slot for the exact match when truncating the other matches.

## Verification

- A regression requests one result for a prefix with both an exact name and another prefix match. It returned two before the fix and one after it.
- The cross-module result-limit regression also passes.
- All 56 CTest tests pass.
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.

No screenshot is needed for this API result-count behavior.
