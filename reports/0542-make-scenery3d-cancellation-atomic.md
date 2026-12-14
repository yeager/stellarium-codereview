# Make Scenery3d scene cancellation atomic

Severity: Medium

## Finding

Scenery3d writes `loadCancel` on the main thread while `loadSceneBackground()` reads it in a QtConcurrent worker. The member was `volatile bool`; `volatile` does not synchronize concurrent C++ accesses, so switching scenes during a background load causes a data race and undefined behavior.

## Fix

Replace the flag with a small `std::atomic_bool` wrapper. The GUI thread requests or resets cancellation, and the worker reads the flag atomically.

## Validation

The Scenery3d plugin and `testSceneLoadCancellation` build. The test passes under ThreadSanitizer with `TSAN_OPTIONS=report_thread_leaks=0`. Replacing the atomic wrapper with the former volatile flag makes ThreadSanitizer report a read/write data race in the regression test.
