# Write script output as UTF-8

**Severity: Medium**

## Finding

`StelScriptOutput::writeLog()` passed `msg.size()` as the byte count for a UTF-8 buffer. `QString::size()` counts UTF-16 code units, so Unicode messages could be truncated in `output.txt`. Characters outside the Basic Multilingual Plane could leave an incomplete UTF-8 sequence.

## Fix

Encode the message once, write the resulting byte array, and warn if the complete line cannot be written.

## Validation

Added a file-based regression test using a four-byte UTF-8 character and its trailing newline. Built `testStelScriptOutput`; all three tests passed.
