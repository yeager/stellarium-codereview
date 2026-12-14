# 0478: Remove the duplicate network test target

Severity: Low

The testing section declared `testNetworkReplyCleanup` twice. With `ENABLE_TESTING=ON`, CMake rejected the second executable target because its name was already in use.

Remove the duplicate declaration and keep the original test target.

Validation: Reconfiguration no longer reports a duplicate target. Generation remains blocked in this checkout because multiple test source files referenced by CMake are missing; no build result is claimed for this patch.
