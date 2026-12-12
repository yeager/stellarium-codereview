# Preserve negative command-line altitudes

Severity: Low

The `--altitude` option used `-1` both as the “not supplied” sentinel and as a valid altitude. Passing `--altitude -1` therefore left the configured altitude unchanged. Invalid strings also converted to zero through unchecked `QVariant::toInt()`.

The command-line parser now tracks whether the option was supplied separately from its value. It accepts any valid integer, including negative values, and warns while ignoring malformed or out-of-range values.

Validation: `stelMain` and `testCLIAltitude` built with Qt 6.11.2 / GCC 15.3.0. All 3 QtTest entries passed. The test covers an omitted value, `-1`, zero, malformed text, and integer overflow.
