# Count fragmented HTTP bytes once

**Severity: Medium**

## Finding

When a request line or header arrived in multiple socket reads, the parser added the entire accumulated line buffer to `currentSize` after every read. This double-counted bytes and could reject a valid request as larger than the configured limit. A 35-byte request split across eight writes was rejected with a 64-byte limit.

## Fix

Count only the bytes returned by each socket read, then append them to the buffered line.

## Validation

The fragmented-request regression test failed before the fix with status `abort`. After the fix, built `RemoteControl-static` and `testRemoteControl`; all 58 Remote Control tests passed. `git diff --check` passed. The patch also applies to a post-0261 source snapshot.
