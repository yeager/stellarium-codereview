# Disconnect cancelled plate-solver replies

Severity: Low

## Finding

`PlateSolver::cancel()` aborted replies while iterating `activeReplies`. `QNetworkReply::abort()` may synchronously emit `finished`; the connected reply handler then removes that reply from `activeReplies` and reports a request failure. This mutates the list during iteration and can produce cancellation callbacks as if the operation had failed.

## Fix

Copy and clear the active-reply list before aborting. Disconnect each reply from the solver first, then abort it and schedule deletion.

## Validation

`testPlateSolver` passes all 10 tests. The cancellation regression test fails when the disconnect is removed: aborting two fake replies synchronously invokes both callbacks.
