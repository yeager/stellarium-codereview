# Honor object-selection removal

## Defect

`setSelectedObject()` replaced the current selection for every action other than `AddToSelection`. Passing `RemoveFromSelection` with one or more objects therefore discarded the rest of the selection and selected the supplied objects instead.

## Change

Handle `ReplaceSelection` and `RemoveFromSelection` separately. Removal now erases only the requested objects and preserves the remaining selection.

## Verification

- Regression coverage confirms single-object and list removals preserve other selected objects and can clear the final entries.
- The new `testStelObjectSelection` regression failed before the fix and passes after it.
- All 55 CTest tests pass.
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.

No screenshot is needed for this selection behavior.
