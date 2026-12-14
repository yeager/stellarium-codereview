# Reapply toolbar visibility after restoring defaults

**Severity: Low**

## Defect

Restore Defaults reloads the toolbar visibility setting in Equation of Time, Pulsars, Quasars, and Exoplanets but does not update the existing toolbar button. A button hidden before the reset remains hidden until restart even though the restored setting is `true`. Reapplying that setting can also register an already visible button more than once.

## Fix

Apply the restored visibility through each plugin's button setter. Make `BottomStelBar::addButton()` ignore a button pointer that is already registered.

## Validation

Built `EquationOfTime-static`, `Pulsars-static`, `Quasars-static`, `Exoplanets-static`, and `stelMain`.
