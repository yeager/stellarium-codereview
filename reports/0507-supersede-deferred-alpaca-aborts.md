# Supersede deferred Alpaca aborts with newer slews

**Severity: Medium**

## Defect

When AbortSlew was sent while a GoTo request was in flight, the client scheduled a repeat abort after pending slew responses. If a newer GoTo was accepted before the old response arrived, the deferred abort could cancel the newer command.

## Fix

Clear the deferred abort only when a newer GoTo passes its checks and is sent. A refused GoTo leaves the pending abort intact. Extend the fake server with per-command response delays and cover both cases.

## Validation

- Build `testTelescopeControl_Alpaca` — passed.
- `testTelescopeControl_Alpaca` — 33 test cases passed.
- The new race regression failed before the fix and passed afterward.
