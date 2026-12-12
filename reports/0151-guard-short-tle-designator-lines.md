# Guard short TLE designator lines

## Finding

`Satellite::parseInternationalDesignator()` indexed the third space-delimited token with `QStringList::at(2)` without checking the line length. A truncated TLE first line can trigger a Qt assertion while constructing a satellite.

## Change

Read the token with bounds-checked `QStringList::value(2)`. Missing fields now produce an empty designator token and use the existing fallback launch year.

## Validation

Built `testSatellites` with Qt 6.11.2. The new regression covers empty, truncated, and valid line 1 token extraction; all 3 selected QtTest cases passed. The full satellite test executable passed 21 tests. `git diff --check` passed. The constructor itself requires initialized `StelApp`, so the regression exercises the exact token extraction used by that constructor path without starting the application.
