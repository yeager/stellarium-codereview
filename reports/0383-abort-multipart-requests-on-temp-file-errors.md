# Abort multipart requests on temporary-file errors

**Severity: Medium**

When the multipart temporary file could not be opened or fully written, `readBody()` consumed bytes from the socket but left the request in `waitForBody`. With no remaining bytes to trigger another read, the request could remain pending indefinitely. A flush failure was logged, but the incomplete file was still parsed and the request marked complete.

Abort the request when opening, writing, or flushing the temporary file fails. Do not parse a partial upload.

## Validation

- Before the fix, `testMultipartTempFileOpenFailure` failed: status remained `waitForBody` after the body bytes had been consumed.
- After the fix, `testMultipartTempFileOpenFailure` passed and the request status was `abort`.
- `testRemoteControl`: passed.
- The regression test points `TMPDIR` at a missing directory below the existing test directory.
- `git diff --check`: passed.
