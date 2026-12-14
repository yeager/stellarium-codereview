# Atomically update imported solar system objects

**Severity: High**

## Defect

`appendToSolarSystemConfigurationFile()` removed existing object sections and synced the configuration before opening the file for append. It ignored `QTextStream` and flush errors, then reported success after attempting an append. A failed or partial write could therefore leave imported objects removed and the configuration truncated while the import appeared successful.

## Fix

Apply removals and appended records to a temporary copy. Check `QSettings`, `QTextStream`, and file flush status, then replace the user's configuration atomically only after the staged update succeeds.

## Validation

Built `testSolarSystemEditor`. The atomic update tests passed for a failed staged update preserving the original file and a successful staged update replacing it.
