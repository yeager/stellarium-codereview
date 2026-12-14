# Avoid duplicate Time Navigator button registration

**Severity: Medium**

## Defect

Restoring Time Navigator defaults calls `setFlagShowButton(true)` while its toolbar button is already registered. The setter appended the same pointer to the button bar again. Hiding the button then removed only one entry, leaving a detached pointer in the bar; destruction could delete the same button twice.

## Fix

Register the button only when it is not already parented by the button bar. A hidden button has no parent and is still re-added when shown.

## Validation

Built the `TimeNavigator-static` target.
