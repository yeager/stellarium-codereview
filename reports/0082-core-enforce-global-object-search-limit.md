# Enforce the global object-search limit

## Defect

`StelObjectMgr::listMatchingObjects()` passed the requested maximum to each object module, then concatenated the results. With multiple modules, the returned vector could exceed the documented limit.

## Change

Sort the merged results and truncate the vector to `maxNbItem` before returning it.

## Verification

- A regression test registers two mock modules, each returning two matches for a requested limit of two. It failed before the fix with four results and passes after the fix with two.
- All 56 CTest tests pass.
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.

No screenshot is needed for this API result-count behavior.
