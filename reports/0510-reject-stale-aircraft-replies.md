# Reject stale aircraft replies after query changes

**Severity: Medium**

## Defect

Changing the observer location, provider, or radius left the previous aircraft list visible. A reply started for the old query could also replace the cache after the change. If the refreshed request failed, the overlay could continue to show aircraft from the previous query.

## Fix

Clear the cached aircraft when its query context changes. Tag in-flight requests with a generation token and ignore replies invalidated by a later location, provider, radius, or disable change. Schedule a fresh request after a stale reply completes.

## Validation

- Build `Planes-static` — passed.
- Build `testAircraftRequestState` — passed.
- `testAircraftRequestState` — 2 test cases passed for current and invalidated request tokens.
- Aircraft helper tests (`testAircraftReplyTimeout`, `testAircraftCoordinates`, and `testAircraftAngleNormalization`) — passed.
