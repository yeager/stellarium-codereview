# Complete partial JSON device writes

**Severity: Medium**

## Finding

`StelJsonParser::write()` sent serialized JSON in one `QIODevice::write()` call and discarded its return value. Devices may accept only part of a buffer in one call. The JSON file could then be truncated while the caller proceeded as if it had been saved.

## Fix

Continue writing from the first unwritten byte until the full document is sent. Return `false` when a write fails, and log that failure at each production call site.

## Validation

Added a limited-write device test that accepts at most three bytes per call and checks that the complete JSON is written. Built `testStelJsonParser`; all eight tests passed.
