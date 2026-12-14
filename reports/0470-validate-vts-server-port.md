# 0470: Validate the VTS server port

Severity: Low

The VTS plugin converted `--serverport` directly to `int` and passed it to `QTcpSocket::connectToHost`, which takes a 16-bit port. A value such as 65537 therefore wraps to port 1; invalid text converts to 0.

Require a parsed port in the range 1–65535 before connecting. Invalid values produce a warning and skip the VTS connection.

Validation: `testVtsProtocol` passed 5/5 QtTest cases, including boundary and malformed values. The `Vts-static` build could not complete because this environment lacks the Qt header `QOpenGLFunctions_1_0`.
