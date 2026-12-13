# Handle invalid telescope slew points JSON

**Severity: Medium**

## Defect

`SlewDialog::loadPointsFromFile()` parsed the user-writable `points.json` without catching parser errors. Malformed JSON could throw while the telescope dialog was loading and terminate the application.

## Fix

Catch parse errors in a small parser wrapper, log the failure, and continue with no stored points. The existing file is left unchanged for recovery.

## Validation

Built `stellarium` and `testStoredPointsJsonParser`. The focused test passed 4 test cases covering valid stored points, malformed JSON, and a non-object root.
