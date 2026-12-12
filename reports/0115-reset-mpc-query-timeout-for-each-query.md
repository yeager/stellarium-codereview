# Reset the MPC query timeout for each query

## Finding

`startCountdown()` only started the timer when it was inactive. When a query completed or was aborted after the first ten seconds, the timer could remain active with a partially elapsed count. A subsequent query then inherited the earlier query's remaining time and could time out before its own 60-second allowance.

## Fix

Reset the countdown to 60 seconds whenever a new user query starts. Redirects continue using the same countdown, so a redirect chain does not extend the request timeout.

## Validation

- Added `testMpcQueryCountdownResets`, which starts from a stale value and checks it resets to the configured timeout.
- Built `SolarSystemEditor-static` and `testSolarSystemEditor` with Qt 6.11.2 and GCC 15.3.0.
- `testSolarSystemEditor`: 14 passed, 0 failed.
- The test covers the shared reset operation, not a timed end-to-end dialog query.
