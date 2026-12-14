# Time out stalled HiPS survey resource requests

**Severity: Low**

## Defect

HiPS survey properties and Allsky image requests had no timeout. A server that accepted but never completed either request left the survey resource pending. An unfinished Allsky reply kept `getAllsky()` returning false, so that survey could not be displayed.

## Fix

Apply the shared 30-second timeout to both resource requests. The existing completion handlers process aborted replies and clear their pending state.

## Validation

- Build `stelMain` — passed.
- `testExoplanetRequestTimeout` — passed. It verifies the shared timeout helper aborts a request to a local server that accepts but does not answer.
- App-level HiPS rendering was not exercised because the application startup failure documented in the previous runtime report prevented a stable runtime reproduction.
