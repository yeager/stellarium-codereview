# Reject invalid custom-object directions

**Severity: Low**

Custom objects normalized their input coordinates without checking for a zero or non-finite vector, then marked the object initialized. Normalizing a zero vector produces NaNs; finite components near the floating-point limit can overflow during the direct norm calculation. These objects could then enter the search and rendering lists, including from the persistent-object file.

Validate and normalize directions using max-component scaling before adding them. Invalid objects remain uninitialized and are skipped; rejected visible markers do not advance the marker counter.

## Validation

- `testCustomObjectDirection`: passed for zero, NaN, subnormal, and maximum finite components.
- `stelMain` built successfully.
- `git diff --check`: passed.
