# Validate Remote Control window dimensions

**Severity: Low**

## Finding

The `window` operation parsed width and height as doubles, then passed them to an `int` slot. Fractional sizes were silently truncated, and zero or negative values were accepted even though they are not valid window dimensions.

## Change

Parse both parameters as positive integers and reject malformed, fractional, zero, negative, or out-of-range values. Add tests for accepted and rejected inputs.

## Verification

- Built `RemoteControl-static` and `testRemoteControl` with Qt 6.11.2 and GCC 15.3.0.
- All 55 `testRemoteControl` cases passed after the change.
