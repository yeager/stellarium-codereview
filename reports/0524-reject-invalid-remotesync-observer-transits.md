# Reject invalid RemoteSync observer transit values

**Severity: Medium**

## Defect

RemoteSync accepted non-finite transit durations and remaining times. A NaN `timeToGo` passed into `SpaceShipObserver` can trigger its constructor assertion in debug builds. In release builds, the transit update can calculate NaN coordinates and store them as the observer's current location. A remaining time greater than the transit duration also violates the constructor's asserted range.

## Fix

Validate both values before changing the observer. Reject non-finite values and reject a nonnegative remaining time greater than a positive transit duration. Negative remaining time remains the existing sentinel for a full-duration transit.

## Validation

- Build `RemoteSync-static` — passed.
- `testRemoteSyncTimeValidation` — passed for valid transit values, NaN, infinity, and a remaining time beyond the duration.
- Code-path review confirmed validation precedes observer construction and replacement.
