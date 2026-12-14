# Apply VTS time commands atomically

**Severity: Low**

## Defect

The VTS `TIME` handler set the Julian date before validating an optional time-rate argument. A command such as `TIME 30000 not-a-number` was rejected after changing the simulation date, leaving clients with a partial command applied.

## Fix

Parse and validate the date and optional rate into a temporary command first. Update the core only after all supplied values are valid.

## Validation

- Build `Vts-static` and `testVtsProtocol` — passed.
- `testVtsProtocol` — passed, including a check that an invalid optional rate leaves the parsed command output unchanged.
- Code-path review confirmed `processMessage()` performs no setter calls until parsing succeeds.
