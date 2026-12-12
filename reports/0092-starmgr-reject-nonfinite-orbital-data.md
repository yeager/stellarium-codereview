# Reject non-finite binary-star orbital data

## Defect

The binary-orbit parser checked numeric conversion status but not whether values were finite. Qt accepts `nan` and `inf` strings as successful conversions, allowing non-finite orbital elements and masses into the shared star map.

## Change

Reject a record if any parsed orbital element, epoch, position, velocity, proper motion, or mass is non-finite. No records are inserted unless all fields pass validation.

## Verification

- The regression reproduced the defect before the fix: a `nan` field was accepted and stored.
- Tests try `nan` and `inf` in every floating-point field; the focused `testBinaryOrbitData` executable passes (5 test cases).
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.
- All 60 CTest tests pass.

No screenshot is needed; the defect is in orbital catalog parsing.
