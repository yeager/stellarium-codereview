# Cancel a previous AAVSO query before replacement

**Severity: Medium**

Starting another AAVSO lookup replaced the stored `HipOnlineReply*` while the earlier request was still pending. The earlier reply had no QObject parent and remained connected to a handler that reads the shared pointer. This leaked the reply and could call the handler after the current pointer had been cleared.

Before starting a new lookup, the plugin now disconnects the previous reply, schedules it for deletion, and clears the pointer. The new reply then becomes the only active reply observed by the handler.

Validation: `OnlineQueries-static` built successfully. `python3 tests/runtime/online-query-overlap.py` compiled the production `queryAAVSO()` and `HipOnlineQuery.cpp` against a local Qt 6 harness with two pending localhost requests; the previous reply was released and the current reply remained active.
