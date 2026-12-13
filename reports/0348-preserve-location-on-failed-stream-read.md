# Preserve locations when stream reads fail

**Severity: Medium**

The `StelLocation` stream extractor wrote fields into the destination before confirming the full record was available. A truncated stream could leave a partially changed location; latitude, longitude, and the Bortle index were also read into uninitialized local variables.

Read into a temporary location and assign it only after the stream succeeds. Initialize scalar fields before extraction. The regression test serializes only a name and confirms that a failed read leaves an existing location unchanged.

## Validation

- `testLocationDistance`: passed.
- The `testLocationDistance` target built successfully.
- The regression test failed before the fix and passed after it.
- `git diff --check`: passed.
