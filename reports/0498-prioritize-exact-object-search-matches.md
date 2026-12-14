# Prioritize exact object search matches

**Severity: Low**

## Defect

Each object module returns exact name matches before partial matches. `StelObjectMgr::listMatchingObjects()` merged those results, sorted all names alphabetically, then applied the global result limit. A partial match from one module could therefore replace an exact match from another module in autocomplete results.

## Fix

Keep exact matches in a separate list during the merge. Sort exact and partial matches by name, then apply the result limit with exact matches first.

## Validation

- Regression test `prioritizesExactMatchAcrossModules` failed before the fix: the one-result query for `zeta` returned `Alpha Zeta` instead of `Zeta`.
- Build target `testObjectSearchLimit` — passed.
- Full `testObjectSearchLimit` suite — 7 passed, 0 failed.
