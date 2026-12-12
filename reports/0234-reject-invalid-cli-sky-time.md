# Reject invalid command-line sky times

Severity: Low

The `--sky-time` regular expression was unanchored and accepted a time substring inside other text. It also checked only the text shape, then passed `QTime::fromString()` results to the Julian-day conversion without checking `QTime::isValid()`. Inputs such as `prefix12:34:56` or `99:34:56` could therefore set the startup time using an invalid clock value.

The parser now requires an exact `hh:mm:ss` value and verifies that the resulting `QTime` is valid before converting it. Invalid values are ignored with the existing warning.

Validation: `stelMain` and `testCLITime` built with Qt 6.11.2 / GCC 15.3.0. All 3 QtTest entries passed. The test covers a valid time, leading/trailing text, and out-of-range hour, minute, and second values.
