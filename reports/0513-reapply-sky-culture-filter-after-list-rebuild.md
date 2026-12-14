# Reapply sky culture filters after list rebuild

**Severity: Low**

## Defect

The View dialog rebuilds its sky culture list on language changes, style changes, and annual refreshes. Those paths did not reapply the active search and time filters, so the list displayed cultures that did not match the visible filter settings. The export refresh path already reapplied the filters.

## Fix

Reapply the current sky culture filters after each list rebuild.

## Validation

- Build `stelMain` — passed.
- Code-path review confirmed the language, style, and annual refresh paths rebuild the list without applying the active filter. The patched paths now call the filter after rebuilding.
