# Initialize Sky Culture Maker metadata enums

## Finding

`Description` left its license, classification, and region enum members uninitialized. The Sky Culture Maker loader assigns classification and region only when the corresponding JSON values match known entries, and does not assign the license there. Missing, empty, or unknown metadata could therefore leave indeterminate enum values that later feed UI selection and serialization.

## Change

Initialize all three metadata enums to their explicit `NONE` values. This gives incomplete or unrecognized metadata a defined state until the user supplies a valid selection.

## Validation

Built `SkyCultureMaker-static` and `testSkyCultureDescription` with Qt 6.11.2. The test confirmed the three defaults; 3 passed, 0 failed including Qt setup and cleanup. `git diff --check` passed.
