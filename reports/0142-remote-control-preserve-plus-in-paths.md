# Preserve plus signs in request paths

## Finding

`HttpRequest::urlDecode()` converted `+` to a space for both URL paths and form components. A plus sign is literal in a URL path, so requests for paths containing `+` were routed using a different path. Form-encoded query and body components still require `+` to decode as a space.

## Change

Keep percent decoding independent of form decoding. Apply plus-to-space conversion only when decoding form parameter names and values.

## Validation

Built and ran the full `testRemoteControl` suite with Qt 6.11.2. The new path/query regression case passed, and the complete suite passed (53 checks). `git diff --check` passed.
