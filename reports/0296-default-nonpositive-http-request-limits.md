# Default nonpositive HTTP request limits

**Severity: Low**

`HttpRequest` accepts its request-size limit as an `int`. A zero or negative value makes `readRequest()` request at most one byte from the socket. `QTcpSocket::readLine()` then makes no progress, so a request parser can remain stuck in its read loop. The Remote Control settings dialog enforces a positive minimum, but the public property setter and stored configuration accept arbitrary integers.

The constructor now replaces nonpositive request and multipart limits with the existing default values. A regression test parses a normal request with a zero request limit.

## Validation

- Reproduced the no-progress read path by tracing `maxSize - currentSize + 1` for zero and negative limits.
- Built `testRemoteControl` and `stellarium`.
- Focused regression test passed: 3 passed, 0 failed.
- Full `testRemoteControl`: 63 passed, 0 failed.
- Global CTest was attempted; 95 of 125 registered tests could not run because their executables were not built in the existing build directory.
