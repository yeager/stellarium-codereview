# Reject partial RemoteSync time updates

**Severity: Low**

## Defect

The RemoteSync client applied the time rate and Julian day through separate setters. Each setter ignores its own invalid value, so a malformed message with one valid and one invalid field could change only half of the requested time state. For example, a valid Julian day with a NaN rate changes only the date; a valid rate with an out-of-range Julian day changes only the rate. The handler still reported the message as handled.

## Fix

Validate the Julian day and time rate together before calling any setters. Reject messages with an out-of-range or non-finite Julian day, or a non-finite rate.

## Validation

- Build `RemoteSync-static` — passed.
- `testRemoteSyncTimeValidation` — passed for valid values, out-of-range Julian days, NaN, and infinite rates.
- Code-path review confirmed validation runs before all time setters.
