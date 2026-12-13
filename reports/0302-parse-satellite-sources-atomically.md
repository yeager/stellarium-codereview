# Parse satellite sources atomically

**Severity: Medium**

## Defect

The TLE and CSV parsers add records to the caller’s hash as they read them. If a later record is malformed, the parser returns `false` but leaves earlier records in the hash. Callers still pass that hash to `updateSatellites()`, so data from a source explicitly reported as invalid can update or add satellites. The failure flag prevents automatic removal, but does not prevent additions and updates.

## Fix

Parse each file into a temporary hash. Merge it into the caller’s collection only after the complete file parses successfully. This applies to both CSV and TLE sources and preserves merging of valid sources.

## Validation

Built `testSatellites` and ran the complete test executable: 28 passed, 0 failed. The regression case contains one valid CSV row followed by a malformed row and verifies that parsing fails without changing the pre-existing hash.
