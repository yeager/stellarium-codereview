# Time out stalled remote textures

**Severity: Low**

## Defect

Remote textures had no timeout. If a server accepted a request but never finished its response, `StelTexture::networkReply` remained active and every subsequent load attempt waited. The affected texture, including HiPS tiles loaded through this path, remained unavailable.

## Fix

Apply the shared 30-second timeout to remote texture requests. An aborted reply reaches the existing completion handler, which records the loading error and clears the pending reply.

## Validation

- Build `stelMain` — passed.
- `testExoplanetRequestTimeout` — passed. It verifies the shared timeout helper aborts a request to a local server that accepts but does not answer.
- The full texture and HiPS rendering path was not exercised; the app-level startup issue is documented in the earlier runtime report.
