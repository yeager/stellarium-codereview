# Time out stalled IP geolocation lookups

**Severity: Low**

## Defect

The IP geolocation request had no timeout. If the configured endpoint accepted a connection but never completed its response, the location lookup remained pending and retained its reply indefinitely.

## Fix

Abort the request after the shared 30-second network timeout. The existing completion handler clears the pending reply and ignores the resulting network error, leaving the current location unchanged.

## Validation

Built `stelMain` with Qt 6.11.2. The shared `NetworkReplyTimeout` helper is already covered by `testExoplanetRequestTimeout`; an end-to-end stalled GeoIP endpoint test was not run.
