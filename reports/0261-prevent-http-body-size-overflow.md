# Prevent HTTP body size overflow

**Severity: High**

## Finding

The HTTP request parser checked `expectedBodySize + currentSize` using signed `int` arithmetic. With `Content-Length: 2147483647`, the addition overflowed, so a body far above `maxSize` was accepted and the parser entered `waitForBody`. Reading the declared body could grow the request buffer toward 2 GiB and terminate the application under memory pressure.

## Fix

Perform the size comparison in 64-bit arithmetic. The request is rejected before body reading when its declared size exceeds the configured request limit.

## Validation

The regression test failed before the fix: the request status was `waitForBody` instead of `abort`. After the fix, built `RemoteControl-static` and `testRemoteControl`; all 57 Remote Control tests passed. `git diff --check` passed.
