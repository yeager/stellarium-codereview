# Guard empty script selection during retranslation

**Severity: High**

## Defect

In scripting-enabled builds, changing the application language dereferenced the script list's current item without checking it. When no `.ssc` scripts are available, the list has no current item and the configuration dialog can crash during retranslation.

## Fix

Check for a current script before refreshing its description. Clear the description when the list is empty.

## Validation

- Build `stelMain` with `ENABLE_SCRIPTING=1` — passed.
- Confirmed that `populateScriptsList()` leaves the current item null when the script list is empty.
