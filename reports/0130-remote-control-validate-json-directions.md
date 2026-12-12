# Validate Remote Control direction vectors

## Finding

The `focus` position and `view` direction endpoints accepted any three JSON array values by calling `toDouble()` without checking their JSON types or values. Nonnumeric values such as `null` silently became zero, and the zero vector was passed to camera direction handling.

## Change

Validate that each component is a finite JSON number and reject the zero vector before applying `focus` or `view` direction changes.

## Validation

Built `RemoteControl-static` and `testRemoteControl` with Qt 6.11.2. All 43 tests passed, including eight new JSON vector cases for valid values, wrong length, strings, nulls, booleans, zero vectors, and malformed JSON.
