# Time out stalled RTS2 requests

Severity: Medium

## Finding

The RTS2 client issues configuration, device information, telescope position, and movement requests without a timeout. If a server accepts a connection but never completes a response, `replyFinished()` is never called. Position polling stops and the client cannot enter its reconnect path, leaving the last telescope state available indefinitely.

## Fix

Apply the shared 30-second network reply timeout to each RTS2 GET, including initial configuration, polling, reconnect, device information, and command requests. Aborted replies then use the existing error and reconnect handling.

## Validation

Built `TelescopeControl_Rts2` successfully. The shared `NetworkReplyTimeout` helper's stalled-request test passed: 3 passed, 0 failed. No RTS2 client integration test simulates a stalled server.
