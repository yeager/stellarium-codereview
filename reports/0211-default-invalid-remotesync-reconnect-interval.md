# Default invalid RemoteSync reconnect intervals

**Severity: Medium**

## Defect

RemoteSync passed the saved `clientReconnectInterval` directly to `QTimer`. A zero value schedules repeated reconnect attempts as soon as the event loop can run; on Qt 6.11.2, a negative interval is warned about and reset to 1 ms. A malformed setting also converts to zero. This can cause a tight reconnect loop after a failed connection.

## Fix

Replace nonpositive intervals with the existing 5000 ms default before setting the timer. Positive configured values are preserved.

## Validation

- `testRemoteSyncReconnectInterval` covers zero, negative, positive, and maximum integer values.
- `RemoteSync-static` builds successfully with Qt 6.11.2.
- `testRemoteSyncReconnectInterval` passes: 4 checks, 0 failures.
- A standalone Qt 6.11.2 check confirmed `QTimer::setInterval(-1)` resets the interval to 1 ms.
