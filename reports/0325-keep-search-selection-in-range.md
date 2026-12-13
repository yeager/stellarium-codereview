# Keep search selection in range

**Severity: Medium**

## Defect

Pressing Up while the completion list was empty set its selected index to `-1`. If asynchronous search results were appended afterward, activating the selected result called `QList::at(-1)` and aborted the process.

## Fix

Keep the selected index at zero while the list is empty, reset it when replacing results, and recover to a valid index when appending results. `getSelected()` now returns an empty result if the index is invalid.

## Validation

Added `emptySelectionRecoversWhenResultsArrive` to `testSearchResultSorting`. Before the fix, the test aborted at `QList::at` with SIGABRT. After the fix, the focused test and all 6 tests in `testSearchResultSorting` passed in the debug build.
