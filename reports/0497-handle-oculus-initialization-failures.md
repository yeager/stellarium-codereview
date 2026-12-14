# Handle Oculus initialization failures

**Severity: Medium**

## Defect

If `ovr_Create()` failed in a release build, `OVRC` logged the error but execution continued. Choosing to continue without a headset then called `ovr_GetHmdDesc()` with a null session. Also, `deinit()` returned immediately when no session existed, leaving a successfully initialized Oculus runtime active after session creation failed.

## Fix

Return from initialization when runtime setup or session creation fails. Track runtime initialization separately from the session and shut the runtime down even when no session was created. Session and graphics resources are still released only when a session exists.

## Validation

- Build target `testOculusResourceState` — passed.
- Focused test `testOculusResourceState` — 7 passed, 0 failed. It covers runtime shutdown after initialization without a session.
- The Oculus SDK is not configured in the review environment, so the Oculus plugin itself could not be built here.
