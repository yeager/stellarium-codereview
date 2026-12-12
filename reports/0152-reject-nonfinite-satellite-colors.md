# Reject non-finite satellite colors

## Finding

`Satellites::parseHintColor()` accepted values when `QVariant::toFloat()` reported a successful conversion. Qt converts the strings `nan`, `inf`, and `-inf` successfully, so these values entered catalog default colors and were later passed to rendering code.

## Change

Reject non-finite RGB components before updating the output color. Invalid input leaves the previous color unchanged.

## Validation

Built `testSatellites` with Qt 6.11.2. The color regression rejects `nan`, positive and negative infinity, and an overflowing numeric string, and confirms that failed parsing preserves the output. The focused test passed; the full satellite test executable passed 21 tests. `git diff --check` passed.
