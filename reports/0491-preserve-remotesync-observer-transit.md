# Preserve RemoteSync observer transit

**Severity: Medium**

## Defect

A positive-duration location message creates a `SpaceShipObserver`, but the handler then unconditionally calls `StelCore::moveObserverTo()`. That call replaces the new observer with a one-second move when the destination is on another planet, or moves immediately when it is on the current planet. Repeated updates can also restart same-planet transit interpolation.

## Fix

Classify transit updates separately from completed locations. Start a transit only when the local observer is idle, preserve an active transit on repeated updates, and notify the landscape manager without calling `moveObserverTo()` until the completed location arrives.

## Validation

- `cmake --build stellarium-build-review --target testRemoteSyncTransitAction RemoteSync-static -j2` — passed.
- `QT_QPA_PLATFORM=offscreen stellarium-build-review/plugins/RemoteSync/src/test/testRemoteSyncTransitAction` — 5 passed, 0 failed.
- The action tests cover starting a transit, retaining an active transit, and applying a completed location.
