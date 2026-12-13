# Keep Planet OBJ loads independent of their owner

**Severity: High**

`Planet::ensureObjLoaded()` launched `loadObjModel()` with a raw `Planet*`. Reloading the Solar System can destroy a planet while that worker is still reading its model path and name. The worker also accessed `StelApp` to start texture loading, extending the race to application teardown.

The worker now receives copies of the path and name, returns a shared model result, and performs no `Planet` or `StelApp` access. Texture loading starts on the main thread after the result is collected. Destroying a pending future releases its shared result when the task completes.

Validation: `stelMain` and `testFutureResultOwnership` built with Qt 6.11.2 and GCC 15.3.0. The focused CTest passed (1/1); it drops a future while its task is pending and verifies that the shared result is released after completion.
