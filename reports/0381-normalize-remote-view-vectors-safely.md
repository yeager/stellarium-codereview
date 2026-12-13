# Normalize RemoteControl direction vectors safely

**Severity: Medium**

RemoteControl accepted any finite nonzero vector, including `[1e308,1e308,1e308]`. These values are used as view directions. The normal vector normalization squares each component, which overflows for this input and can place non-finite values in the view transform.

Scale each component by the largest absolute component before calculating the norm, then return a unit direction. This keeps the normalization finite for large and subnormal input magnitudes.

## Validation

- `testRemoteControl testFiniteJsonVector3`: passed with large and small finite direction vectors, checking that parsed outputs are unit length.
- `testRemoteControl`: passed.
- `git diff --check`: passed.
