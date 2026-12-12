# Handle HTTP header names case-insensitively

## Finding

The Remote Control HTTP parser stored request header names with their original capitalization but looked up fields such as `Content-Length` and `Content-Type` using fixed capitalization. HTTP field names are case-insensitive, so valid lowercase or mixed-case headers were ignored. A form request could be treated as bodyless and its fields lost.

## Change

Normalize header names to lowercase when parsing them and normalize names passed to the public lookup methods. Update internal lookups and cookie handling to use the normalized keys.

## Validation

Built `testRemoteControl` and ran targeted parser tests with Qt 6.11.2. Lowercase and mixed-case `Content-Length` and `Content-Type` requests parsed their bodies and form parameters correctly; invalid content lengths remained rejected. All 8 targeted checks passed. `git diff --check` passed.
