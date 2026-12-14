# 0478: Remove the duplicate network test target

Severity: Low

The testing section declared `testNetworkReplyCleanup` twice. With `ENABLE_TESTING=ON`, CMake rejected the second executable target because its name was already in use.

Remove the duplicate declaration and keep the original test target.

Validation: CMake configured successfully after restoring patch-series test sources missing from the local checkout. The `testNetworkReplyCleanup` target is declared once.
