# Preserve Solar System configuration exports

**Severity: Medium**

The export dialog removed an existing destination before copying the user configuration. Selecting the source file itself deleted `ssystem_minor.ini`; the subsequent copy then failed because its source no longer existed. Any other copy failure after deletion also lost the previous destination.

Copy through `QSaveFile` and commit only after the source has been read successfully. Treat copying a file onto itself as a successful no-op. The dialog no longer deletes the destination before starting the copy.

## Validation

- Regression tests cover a missing source with an existing destination, copying a file onto itself, and replacing an existing destination.
- `testSolarSystemEditor`: 21 passed, 0 failed.
- `git diff --check`: passed.
