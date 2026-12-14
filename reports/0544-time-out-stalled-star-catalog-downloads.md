# Time out stalled star-catalog downloads

Severity: Low

## Finding

`ConfigurationDialog::downloadStars()` waits for the star-catalog reply to finish but sets no timeout. A server that accepts the request and leaves the connection open keeps the download active indefinitely, with the progress state and cancel control left in place. Redirected requests had the same gap.

## Fix

Attach the shared network-reply timeout to the initial request and every redirected request. Timeout aborts the reply and follows the existing error and finished cleanup paths.

## Validation

`stelMain` compiles with the timeout calls. The existing `testExoplanetRequestTimeout` local-server test passes and confirms that the shared timeout aborts a stalled reply.
