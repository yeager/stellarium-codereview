# Reject invalid Astrometry submission IDs

**Severity: Medium**

## Finding

The upload handler converted a missing or invalid `subid` to `0`, reported upload success, and started polling `/api/submissions/0`. A server error or malformed response therefore left the plate-solving flow polling an invalid submission.

## Fix

Validate the JSON response and require `subid` to be a positive integral ID representable as an `int`. Invalid responses now emit `uploadFailed` and do not start polling.

## Validation

Added coverage for a valid ID and malformed JSON, missing, zero, negative, fractional, out-of-range, and string IDs. Built `testPlateSolver`; the focused checks and complete test target passed.
