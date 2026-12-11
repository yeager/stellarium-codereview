# Reject short serialized location lines

## Finding

`StelLocation::createFromLine()` indexed the first eight tab-separated fields without validating the record length. The location database loader checked this length before calling the parser, but other callers, including observation-list handling, call it directly. A short serialized location could therefore trigger an out-of-range access.

## Change

Return the default invalid `StelLocation` when fewer than eight fields are present. This keeps validation in the parser and protects every caller.

## Validation

- `cmake --build /tmp/stellarium-review-build --target testLocationDistance -j6` — passed.
- `QT_QPA_PLATFORM=offscreen /tmp/stellarium-review-build/src/testLocationDistance` — 6 passed, including the short-record case.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` — 42/42 passed.

No screenshot applies to this parser failure.
