# Reject non-finite VTS time values

## Finding

The VTS `TIME` command parsed its Julian date and optional time rate with `QByteArray::toDouble`. Qt accepts `nan` and infinity spellings as valid doubles. Passing these values to the core time setters can corrupt the simulation date or time rate.

## Fix

Require both parsed values to be finite before applying the command. The new protocol test covers a valid Julian date and rejects `nan`, `inf`, `-inf`, and malformed input.

## Validation

Built `testVtsProtocol` and ran it successfully: 4 passed, 0 failed.
