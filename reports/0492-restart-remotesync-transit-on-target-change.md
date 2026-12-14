# Restart RemoteSync transit on target changes

**Severity: Low**

## Defect

Patch 0491 preserves an active transit when repeated location messages arrive. If the server changes the destination during that transit, the client also preserves the old target and keeps moving toward it until a later completed-location message arrives.

## Fix

Compare the active transit target with the incoming location. Continue the transit only when they match; start a new transit when the target changes.

## Validation

- \`cmake --build stellarium-build-review --target testRemoteSyncTransitAction RemoteSync-static -j2\` — passed.
- \`QT_QPA_PLATFORM=offscreen stellarium-build-review/plugins/RemoteSync/src/test/testRemoteSyncTransitAction\` — 5 passed, 0 failed.
- Regression coverage checks that a matching active target continues and a changed target starts a new transit.
