# Reject invalid tone-mapping parameters

**Severity: Medium**

## Finding

The tone-mapping dialog allowed zero for display adaptation luminance, maximum display luminance, and gamma. The setters and saved-settings loader used these values in logarithms and reciprocals. Zero therefore produced non-finite intermediate values and could corrupt the rendered colors. Scripts and edited configuration files could also supply negative or non-finite values.

## Change

Require positive finite values in tone-reproducer setters and when loading the three display parameters. Values below the dialog's 0.1 minimum are rejected. Set the same minimum in the dialog controls.

## Verification

- Built `stelMain` with Qt 6.11.2 and GCC 15.3.0.
- `testPositiveFiniteValue` passed, covering zero, negative, infinite, NaN, below-minimum, and valid inputs. It also checks that the fallback gamma has a finite reciprocal.
