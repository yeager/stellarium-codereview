# Handle invalid observing list JSON

**Severity: Medium**

## Defect

Opening the observing list dialog parsed its saved JSON without handling `StelJsonParser` exceptions. Malformed files could terminate the application. Valid JSON with a missing or wrongly typed `observingLists` member left the list map empty and later code accessed its first key.

## Fix

Validate the document structure and catch parser errors. On failure, initialize an in-memory empty list and skip legacy-bookmark migration. Keep the existing file unchanged until the user explicitly saves list data.

## Validation

Built `stellarium` and `testObsListJsonParser`. The focused test passed 4 test cases for valid documents, malformed JSON, unexpected root types, and an invalid `observingLists` member.
