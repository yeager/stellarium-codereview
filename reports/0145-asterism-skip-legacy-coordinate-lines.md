# Skip obsolete coordinate-based asterism lines

## Finding

`Asterism::read()` detected legacy coordinate arrays but continued parsing them as telescopic asterisms. That type does not add a new object to the asterism list. With an interior point, the parser then copied `asterism.back()` from an empty list, causing a crash while loading affected sky cultures.

## Change

Reject legacy coordinate-based lines immediately after detection. Add a small format check that can be tested independently, with cases for coordinate pairs, star identifiers, and empty input.

## Validation

Built `stelMain` and `testAsterismData` with Qt 6.11.2. The test executable reported 4 passed, 0 failed (including Qt setup and cleanup). Four installed sky cultures contain the legacy coordinate format: Arabic Arabian Peninsula, Arabic Indigenous, Boorong, and Kamilaroi. `git diff --check` passed.
