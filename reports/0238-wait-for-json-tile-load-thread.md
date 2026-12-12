# Wait for tile JSON loading threads before destruction

Severity: High

Remote sky-image tiles are deleted after they stop being used. JSON descriptors are parsed on a child `QThread`, but the worker kept a raw pointer to its tile and wrote the result and error flag into that object. The tile destructor waited only 1 ms, then called `terminate()` without waiting for the thread to stop. If parsing outlasted that interval, the worker could access a destructing tile and Qt could destroy its still-running child thread.

The worker now keeps its result and error state locally. The tile reads them after the thread finishes, and its destructor waits for an active child thread before proceeding with destruction.

Validation: `stelMain` built with Qt 6.11.2 / GCC 15.3.0. `testStelSkyImageTile` built and ran: 15 test cases passed; `polygonDataIsSerialized` failed at the existing `Q_ASSERT(pol->checkValid())` in `StelSkyImageTile.cpp:561`, outside the changed code.
