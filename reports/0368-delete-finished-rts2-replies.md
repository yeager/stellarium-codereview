# Delete finished RTS2 replies

**Severity: Low**

`TelescopeClientJsonRts2::replyFinished()` handled successful and failed replies without scheduling them for deletion. The RTS2 manager polls repeatedly, so each completed reply remained alive until its manager was destroyed.

Schedule every reply for deferred deletion as soon as the finished signal handler begins. This covers all success, error, and early-return paths.

## Validation

- `testRts2Response`: 5 passed, 0 failed, including deferred deletion of a finished reply.
- `TelescopeControl_Rts2` and the test target built successfully.
- `git diff --check`: passed.
