# Parent the TelescopeTCP socket

**Severity: Low**

`TelescopeTCP` allocated its `QTcpSocket` without a QObject parent. Stopping a client calls `hangup()`, which aborts the connection, then releases the client object; the socket allocation remained alive.

The socket is now a child of `TelescopeTCP`, so QObject destruction releases it. A regression test creates a TCP client, captures its socket in a `QPointer`, and checks that the pointer clears when the client is destroyed.

Validation: `TelescopeControl-static`, `stelMain`, and `testTelescopeTcpSocketOwnership` built with Qt 6.11.2 and GCC 15.3.0. The focused CTest passed (1/1).
