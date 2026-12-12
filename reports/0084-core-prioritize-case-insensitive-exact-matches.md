# Prioritize case-insensitive exact matches

## Defect

Object names are matched case-insensitively, but the default module matcher recognized an exact match only when the query's capitalization was identical. Lowercase queries could therefore place a longer name ahead of the exact object name.

## Change

Compare the query and candidate with `Qt::CaseInsensitive` for exact-match priority.

## Verification

- A regression searches for `zeta` among `Zeta` and `Alpha Zeta`. It returned `Alpha Zeta` first before the fix and `Zeta` first after it.
- The per-module and cross-module result-limit regressions pass.
- All 56 CTest tests pass.
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.

No screenshot is needed for this search ordering behavior.
