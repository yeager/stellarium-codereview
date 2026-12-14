# Time out stalled HiPS source catalogue requests

**Severity: Low**

## Defect

`HipsMgr::loadSources()` entered `Loading` and changed to `Loaded` only after every source reply emitted `finished`. A source that accepted a request but never completed its response left the manager in `Loading` indefinitely.

## Fix

Apply the shared 30-second timeout to each source request. An aborted reply emits `finished`, so the existing handler can account for that source and allow loading to complete.

## Validation

- Build `stelMain` — passed.
- `testExoplanetRequestTimeout` — passed. It verifies the shared timeout helper aborts a request to a local server that accepts but does not answer.
- The full HiPS application path was not exercised; the application startup failure documented in the previous runtime report prevented a stable app-level reproduction.
