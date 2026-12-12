# Reject non-finite Remote Control time rates

## Finding

The Remote Control `time` endpoint rejected non-finite Julian dates but passed any successfully parsed `timerate` directly to `StelCore::setTimeRate()`. Values such as `nan`, `inf`, and numeric overflow could therefore replace the simulation clock rate with a non-finite value.

## Change

Parse `timerate` with the existing finite-double helper before changing the simulation rate. Invalid values now leave the current rate unchanged and follow the endpoint's invalid-parameter response path.

## Validation

Built `testRemoteControl` and ran its finite-double test cases with Qt 6.11.2. All 11 checks passed, including NaN, positive and negative infinity, overflow, and ordinary finite values. `git diff --check` passed.
