# Replace Solar System configuration files atomically

**Severity: Medium**

The Replace Configuration action removed the current user `ssystem_minor.ini` before copying the selected file. If the user selected that same file, the operation deleted its own source, failed to copy, and restored the installed defaults. A failed replacement could also discard an existing custom configuration.

Use the atomic copy helper from patch 0364. Keep the existing configuration if replacement fails; restore the installed default only when there was no user configuration to preserve.

## Validation

- `testSolarSystemEditor`: 21 passed, 0 failed. Its file-copy cases cover same-file copies and preservation of an existing destination when the source is missing.
- `git diff --check`: passed.
