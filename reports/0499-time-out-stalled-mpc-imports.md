# Time out stalled MPC imports

**Severity: Low**

## Defect

A URL based MPC import had no transfer timeout. If a server accepted the request but stopped sending data, the progress indicator remained active and the import controls stayed disabled until the user pressed Abort.

## Fix

Abort the request after 30 seconds without download progress. Each progress update restarts the timer. The existing completion handler then reports the error, removes the progress indicator, and re-enables the interface.

## Validation

- Build target `SolarSystemEditor-static` — passed.
- Build target `testMpcImportDownloadTimeout` — passed.
- The test uses a local TCP server that accepts the request and sends no response. The reply aborts after the configured short test timeout; 3 test cases passed, 0 failed.
