# Validate saved dialog geometry

**Severity: Low**

## Defect

Both dialog implementations converted saved position and size components with `QString::toInt()` without checking conversion status. Malformed or out-of-range configuration values became zero. Invalid positions could place a dialog at the screen origin instead of using the centered fallback.

## Fix

Parse both integers with conversion status checks and accept the pair only when both values are valid. Invalid position pairs use the centered default; invalid size pairs use the existing default size behavior.

## Validation

Built `stellarium` and `testStelDialogConfig`. The focused test passed 4 tests, including malformed, incomplete, extra-field, and overflow inputs.
