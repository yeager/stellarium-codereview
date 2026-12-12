# Release completed online query replies

**Severity: Medium**

## Finding

Both OnlineQueries status handlers only delete `HipOnlineReply` when its status is neither `HipQueryQuerying` nor a terminal status. The enum has only `HipQueryQuerying`, `HipQueryErrorOccured`, and `HipQueryFinished`, so completed and failed lookups skip cleanup. Each lookup retains its `HipOnlineReply` and underlying `QNetworkReply`; repeated queries grow the retained objects for the lifetime of the plugin.

## Fix

Handle the terminal states after displaying or parsing their results. Disconnect the status signal, clear the stored pointer, and schedule the completed reply for deletion. Apply this to both the standard and AAVSO handlers.

## Validation

- `python3 tests/runtime/online-query-reply-lifecycle.py --expect-leak` passes on the original source: four local HTTP cases retain one additional `QNetworkReply` each.
- `python3 tests/runtime/online-query-reply-lifecycle.py` passes on the patched source: standard and AAVSO handlers release both successful and HTTP 500 replies.
- `cmake --build /home/yeager/Dokument/ChatGPT/Github/stellarium-build-review --target OnlineQueries-static --parallel 4` completes successfully.

The runtime check compiles the production `HipOnlineQuery.cpp` and extracts the production status handlers into a small harness. It serves responses from a local TCP server; no external service is contacted. It writes temporary build files inside this repository and removes them after the run. See the [before output](../evidence/runtime-tests/before-online-query-reply-lifecycle.log) and [after output](../evidence/runtime-tests/after-online-query-reply-lifecycle.log).
