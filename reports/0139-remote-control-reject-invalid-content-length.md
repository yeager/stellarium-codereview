# Reject invalid HTTP content lengths

## Finding

The Remote Control HTTP parser converted `Content-Length` to an integer without checking conversion success or sign. Negative, empty, non-numeric, and overflowing values therefore became a zero or negative body size. That could cause the parser to complete a request without consuming the declared body, or to read using a negative byte count.

## Change

Require any present `Content-Length` value to parse as a non-negative integer. Abort the request when parsing fails or the value is negative.

## Validation

Built `testRemoteControl` and ran the invalid content-length cases with Qt 6.11.2. Negative, empty, non-numeric, and overflowing values were all rejected (6 test checks passed). `git diff --check` passed.
