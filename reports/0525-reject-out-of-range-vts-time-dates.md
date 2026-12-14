# Reject out-of-range VTS time dates

**Severity: Low**

## Defect

VTS time parsing accepted any finite date offset. The handler then called `setJD()`, which ignores Julian days outside Stellarium's supported range, before applying a valid optional rate. Such a command could therefore change only the rate.

## Fix

Validate the offset after conversion from the VTS 1950 epoch and reject commands whose resulting Julian day is outside the supported range. Use the same epoch constant for validation and application.

## Validation

- Build `Vts-static` and `testVtsProtocol` — passed.
- `testVtsProtocol` — passed, including a check that an out-of-range date leaves the parsed command output unchanged.
- Code-path review confirmed parsing succeeds before either core setter is called.
