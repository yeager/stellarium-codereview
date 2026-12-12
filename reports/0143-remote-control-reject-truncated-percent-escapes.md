# Reject truncated percent escapes during URL decoding

## Finding

`HttpRequest::urlDecode()` converted a percent sign and any following hexadecimal digits, even when fewer than two digits remained. An incomplete escape such as `%2` was therefore changed into byte `0x02` instead of being left unchanged.

## Change

Decode an escape only when exactly two hexadecimal digits follow `%`. Leave truncated and non-hex escapes unchanged.

## Validation

Built and ran the full `testRemoteControl` suite with Qt 6.11.2. The new cases cover valid, truncated, and invalid escapes; the full suite passed (54 checks). `git diff --check` passed.
