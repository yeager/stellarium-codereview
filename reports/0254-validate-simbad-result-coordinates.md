# Validate SIMBAD result coordinates

**Severity: Medium**

## Finding

`SimbadLookupReply::httpQueryFinished()` checked only whether the two response fields converted to doubles. Qt accepts `nan` and infinity spellings as successful conversions, and the parser also accepted declinations outside ±90 degrees. Invalid coordinates were passed to `spheToRect()` and stored in search results.

## Fix

Require finite right ascension in [0, 360] degrees and finite declination in [-90, 90] degrees before converting them to radians. Leave output values unchanged when parsing fails.

## Validation

- A reproduction confirms the old conversion checks accept a NaN right ascension and a declination of 91 degrees.
- `testSimbadCoordinates` covers valid boundaries, NaN, infinities, out-of-range values, malformed input, and unchanged outputs on failure.
- The focused test and full `stellarium` target build successfully.
- See [before reproduction](../evidence/runtime-tests/before-simbad-coordinate-validation.txt) and [after validation](../evidence/runtime-tests/after-simbad-coordinate-validation.txt).
