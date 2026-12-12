# Match MPC network replies to their request

## Finding

The import window uses one `QNetworkAccessManager` for URL imports and MPC searches. Each operation connects to the manager-wide `finished` signal, but both handlers processed every reply. Because search controls remain active during a URL import, a reply from either request could be consumed by the other handler, clearing the wrong operation state and parsing unrelated response data.

## Fix

Return from each handler unless the completed reply matches that operation's active reply. This leaves the other operation's handler connected until its own reply completes.

## Validation

- `SolarSystemEditor-static` builds successfully.
- The complete `testSolarSystemEditor` suite passes under Qt 6.11.2 (15 tests).
- The overlapping-request path is verified by tracing the shared `finished` connections and per-operation reply pointers; the test suite does not exercise live network requests.
