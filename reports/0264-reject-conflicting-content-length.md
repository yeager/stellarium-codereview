# Reject conflicting Content-Length headers

**Severity: High**

## Finding

The HTTP request parser accepted multiple `Content-Length` headers and used one value to determine where the request body ended. Conflicting values therefore caused the parser to leave bytes from the same request available as a subsequent request on a persistent connection. A request with lengths 3 and 6 was marked complete after parsing only three body bytes.

## Fix

Reject requests whose repeated `Content-Length` values differ. Identical repeated values remain accepted.

## Validation

The regression test with conflicting lengths failed before the fix because the request was marked complete. After the fix, the targeted test passed. Built `RemoteControl-static` and `testRemoteControl`; all 61 Remote Control tests passed.
