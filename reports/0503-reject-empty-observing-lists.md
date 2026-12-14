# Reject empty observing-list maps

**Severity: Medium**

## Defect

The observing-list parser accepted `{"observingLists":{}}` as valid. The dialog then received an empty list map and called `firstKey()` while selecting a default list, which asserts on an empty map.

## Fix

Reject an empty `observingLists` map. The dialog's existing invalid-file path creates an in-memory default list and leaves the input file untouched until the user saves.

## Validation

- Build `testObsListJsonParser` — passed.
- `testObsListJsonParser` — 4 test cases passed, including rejection of an empty `observingLists` map while preserving the output parameter.
- Patch application check against the post-0502 baseline — passed.
