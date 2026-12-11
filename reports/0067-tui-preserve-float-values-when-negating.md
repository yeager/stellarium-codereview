# Preserve fractional values when negating TUI numbers

## Defect

`TuiNodeFloat` and `TuiNodeDouble` assign the negated value to an `int` for their range check. This truncates fractional values. The value is negated before the check, so a failed range check leaves a negative out-of-range value behind.

## Change

Check the negated value in its original type and assign it only when it remains within the configured range. The double editor also refreshes its text buffer from the resulting value.

## Verification

- Before the fix, all four new regression cases failed: float and double values lost their fractional part, and positive-only ranges received a negative value.
- `cmake --build /tmp/stellarium-review-build --target testTuiNodeNumeric testTuiNodeEnum -j4` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build -R '^testTuiNode(Numeric|Enum)$' --output-on-failure` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` passed all 47 test executables.
