# Prevent HTTP request limit overflow

**Severity: Medium**

`HttpRequest` computes the next line-read size as `maxSize - currentSize + 1` using `int`. With `maxRequestSize` set to `INT_MAX`, the initial calculation overflows to a negative size. A normal request then makes no progress; the parser repeatedly asks `QTcpSocket::readLine` for a size below 2 and loops indefinitely.

The request byte counter and line-read size now use `qint64`, preserving the extra-byte overflow check without overflowing at the largest supported `int` limit.

## Validation

- Reproduced the hang with an ordinary GET request and `maxRequestSize=INT_MAX` before the fix.
- `testRemoteControl`: 62 passed, 0 failed.
- Built `RemoteControl-static`, `testRemoteControl`, and `stellarium`.
