# Preserve ephemeris selection reset

**Severity: Low**

## Defect

Rebuilding the ephemeris table cleared its rows after setting the displayed marker index to `-1`. Qt can emit `itemSelectionChanged` during `clear()` while the old current item is still available. The handler then restored the old index, leaving a chart marker selected despite no selected table row.

## Fix

Block table signals while clearing its rows and guard the selection handler when there is no current item.

## Validation

- Build `stelMain` — passed.
- Qt 6.11.2 probe confirmed that clearing a selected `QTreeWidget` can emit `itemSelectionChanged` before its old current item is discarded.
