# Time out satellite import dialog downloads

**Severity: Low**

## Defect

Satellite update requests had a timeout, but the separate import dialog requests did not. A source that accepted a connection and never finished its response left the dialog in its downloading state until the user cancelled.

## Fix

Apply the shared 30-second network reply timeout to each TLE source request. The existing completion handler finalizes the batch when an aborted request finishes.

## Validation

Built `Satellites-static`. `testExoplanetRequestTimeout` passed (3/3). The import dialog has no initialized GUI/network test harness.
