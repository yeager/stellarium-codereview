# Recalculate rise and set times after timezone changes

**Severity: Low**

## Defect

The rise, transit, and set caches in object HTML, narration, and map output were keyed by object, planet, local date, and observer coordinates. They omitted the UTC offset. Changing the timezone without changing the local date or location could therefore reuse event times calculated for the previous offset. In a runtime reproduction, changing Europe/London to Europe/Paris at 2026-01-01 12:00 UTC and longitude 30.086 degrees changed Arcturus's reported rise from 23:28 (previous date) to 00:32 on the current date; the HTML output incorrectly showed no rise while map output recalculated it.

## Fix

Include the current UTC offset in each of the three rise, transit, and set cache invalidation conditions.

## Validation

- Build `stellarium` — passed.
- The original app-level reproduction confirmed the stale HTML result before the fix. Post-fix runtime verification could not complete: the application segfaulted during startup before the startup script ran. The same startup failure occurred when running an existing runtime test.
- `git diff --check` on the patch — passed.
