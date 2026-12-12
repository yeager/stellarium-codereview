# Allow multipart bodies at the configured size limit

## Finding

Multipart uploads were aborted when the received body size was greater than or equal to `maxMultiPartSize`. The documented limit allows bodies that do not exceed the configured size, so an upload exactly at the limit was incorrectly rejected.

## Change

Reject multipart data only when its size exceeds the configured maximum. Add a regression case whose body size exactly matches the limit.

## Validation

Reproduced the failure with the original `>=` comparison: the exact-limit multipart case was aborted. With the corrected comparison, all seven `testMultipartFile` checks passed under Qt 6.11.2. `git diff --check` passed.
