# Handle invalid persistent custom object JSON

**Severity: Medium**

## Defect

`CustomObjectMgr` parsed `persistentCustomObjects.json` during module initialization without catching `StelJsonParser` errors. Malformed JSON raised an uncaught exception and could stop Stellarium from starting.

## Fix

Catch parser errors while loading persistent custom objects, log the file and error, and leave the invalid file untouched. The application continues with no persistent custom objects loaded.

## Validation

Built `stellarium` and `testCustomObjectJsonParser`. The focused test passed 4 test cases for valid data and malformed JSON, including verifying that failed parsing leaves the output map unchanged.
