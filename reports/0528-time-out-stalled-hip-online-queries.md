# Time out stalled HIP online queries

**Severity: Low**

## Defect

HIP/AAVSO requests had no timeout. If the endpoint accepted a request but never completed its response, `HipOnlineReply` stayed in `HipQueryQuerying` because its completion handler was never called. The query status and associated UI remained pending until the request was otherwise destroyed.

## Fix

Apply the shared 30-second network reply timeout to HIP requests. An aborted reply reaches the existing completion handler and reports a network error.

## Validation

- `OnlineQueries-static` — built successfully.
- `testSimbadResponse` — passed, including its local server test for aborting a stalled request through the shared timeout helper.
- The configured AAVSO endpoint and UI were not exercised end to end.
