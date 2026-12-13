# Reject invalid RTS2 positions

**Severity: Medium**

The RTS2 `/api/get` handler converted absent or nonnumeric `TEL.ra` and `TEL.dec` fields to zero. A malformed HTTP 200 response could therefore replace the last valid telescope position with RA 0°, Dec 0°.

Validate the JSON structure, numeric coordinate fields, and coordinate ranges before updating the telescope position. Invalid responses keep the current position and schedule the next poll.

## Validation

- `testRts2Response`: 4 passed, 0 failed. Cases cover malformed JSON, missing fields, wrong types, and out-of-range values; failures leave output coordinates unchanged.
- `TelescopeControl_Rts2` and the test target built successfully.
- `git diff --check`: passed.
