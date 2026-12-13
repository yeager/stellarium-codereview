# Time out stalled SIMBAD requests

**Severity: Medium**

`SimbadLookupTask::run()` waits for the lookup reply to finish before returning its thread-pool worker. A SIMBAD server that accepts the connection but never sends a response leaves the reply in `Querying`, so the task and RemoteControl request wait indefinitely. Repeated stalled lookups can consume the global thread pool.

SIMBAD replies now abort after 30 seconds. The resulting network error completes the existing reply path and releases the waiting task.

Validation: `testSimbadResponse` includes a local TCP server that accepts but does not answer; the request is aborted and emits `OperationCanceledError`. CTest passed (1/1). `SimbadSearcher.cpp` compiled with the configured project flags.
