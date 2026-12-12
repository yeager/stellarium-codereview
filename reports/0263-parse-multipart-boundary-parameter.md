# Parse multipart boundary parameters

**Severity: Medium**

## Finding

The HTTP request parser treated the entire remainder of a `Content-Type` header after `boundary=` as the multipart boundary. A valid header with an additional parameter, such as `boundary=boundary; charset=utf-8`, therefore failed to parse uploaded files. Quoted boundaries followed by parameters failed as well.

## Fix

Parse semicolon-delimited media type parameters, match the boundary parameter without regard to case, trim whitespace, and remove surrounding quotes.

## Validation

Added regression cases for unquoted and quoted boundaries followed by `charset=utf-8`. Both cases failed before the fix because no uploaded file was parsed. Built `RemoteControl-static` and `testRemoteControl`; the focused multipart tests passed and all 60 Remote Control tests passed. `git diff --check` passed.
