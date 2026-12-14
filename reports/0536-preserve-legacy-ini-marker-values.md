# Preserve legacy INI marker values

Severity: Medium

## Finding

Patch 0534 introduced a reserved `@StelIniBase64:` value marker. Its reader decoded any canonical Base64 payload after that prefix. An existing plain string such as `@StelIniBase64:dmFsdWU=` was therefore changed to `value` when loaded, even though it had not been written by the new encoder.

## Reproduction

Read `key = @StelIniBase64:dmFsdWU=` with `readStelIniFile`. Before this fix, the result was `value` instead of the original text. The new regression test failed against the 0534 implementation and passes with this patch.

## Fix

Decode a marker value only when re-encoding the decoded text produces the exact input representation. This preserves legacy marker-like strings while still decoding values emitted by the writer.

## Validation

Built `testStelIniParser` and ran the complete target: 11 passed, 0 failed.
