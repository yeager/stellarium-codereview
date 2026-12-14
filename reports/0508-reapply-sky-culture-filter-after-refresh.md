# Reapply sky culture filters after refresh

**Severity: Low**

## Defect

After a sky culture list change, `updateSkyCultureGUI()` rebuilt the list but did not reapply the search text or optional time filter. The search field could retain its text while the rebuilt list showed cultures that did not match it.

## Fix

Reapply the active filters after the list and time range controls have been refreshed.

## Validation

- Build `stelMain` — passed.
- Reviewed the `skyCultureListChanged` update path and confirmed filtering runs after the list and time controls are rebuilt.
