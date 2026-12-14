# 0484: Time out release checks

Severity: Low

The Help dialog's GitHub release check had no timeout. If the server accepted the request but did not respond, the dialog remained in `Updating` and later checks were rejected as already in progress.

Abort the reply after the shared 30-second network timeout so the existing error handler resets the state.

Validation: `stelMain` built successfully. The shared `testExoplanetRequestTimeout` test passed 3/3 cases for the same reply-timeout helper used by this request.
