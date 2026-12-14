# Preserve WUT category after retranslation

**Severity: High**

## Defect

Retranslating the AstroCalc dialog rebuilt the What's Up Tonight category list without restoring its current selection. Existing result rows remained visible. Double-clicking a row then dereferenced the missing category item in `getWUTObjectType()`, and XLSX export dereferenced it when naming the sheet.

## Fix

Preserve the selected category by its stable enum value across list rebuilds, then recalculate the results. Guard object selection and export paths when no category is selected.

## Validation

- Build `stelMain` — passed.
- Build `testWutCategorySelection` — passed.
- `testWutCategorySelection` — passed (2 cases).
