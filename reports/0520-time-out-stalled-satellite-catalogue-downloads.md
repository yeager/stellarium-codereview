# Time out stalled satellite catalogue downloads

**Severity: Low**

## Defect

Satellite TLE downloads had no timeout. If a server accepted a request but never completed its response, `saveDownloadedUpdate()` was never called. The update remained in progress and its progress indicator stayed active.

## Fix

Apply the shared 30-second network reply timeout to each TLE download. Aborting a stalled reply triggers the existing `finished` handler, which records the failed source and completes the update after all replies finish.

## Validation

- Build `Satellites-static` — passed.
- `testExoplanetRequestTimeout` — passed. It verifies the shared timeout helper aborts a request to a local server that accepts but does not answer.
- `git diff --check` on the patch — passed.
