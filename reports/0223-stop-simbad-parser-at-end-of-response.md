# Stop SIMBAD parsing at the end of a response

Severity: High

`SimbadLookupReply::httpQueryFinished()` skipped blank identifier lines with a loop that did not check whether the reply had ended. If a truncated response ended after the object type or contained only blank lines in the identifier section, `readLine()` kept returning an empty byte array and the loop ran forever in the finished-signal handler. This could freeze Stellarium's UI thread.

The parser now reads non-empty identifier lines through a helper that stops at EOF. An incomplete response sets the lookup error status and returns normally.

The new `testSimbadResponse` covers both blank-line skipping and EOF after blank lines. Both test cases pass (4 QtTest entries including setup and cleanup). The complete `stellarium` target builds successfully with this change under Qt 6.11.2 / GCC 15.3.0.
