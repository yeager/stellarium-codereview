# Limit annual observability events to the current year

**Severity: Medium**

Observability calculates data for 365 days in a common year and 366 days in a leap year. Its heliacal, acronychal, and cosmical event searches always scanned 366 slots. After moving from a leap year to a common year, slot 366 could retain the previous year's values and be reported as an event in the new year.

Both searches now stop at the current year's day count. A shared day-boundary check excludes index 365 in a 365-day year and includes it in a leap year. Regression tests cover both boundaries.

Validation:

- `cmake --build . --target testObservabilityEventDay Observability-static -j2` — passed.
- `QT_QPA_PLATFORM=offscreen ./testObservabilityEventDay` — 6 passed, 0 failed.
