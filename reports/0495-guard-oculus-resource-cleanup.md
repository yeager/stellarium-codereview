# Guard Oculus resource cleanup

**Severity: Medium**

## Defect

When the Oculus runtime is available but no headset is connected, initialization returns before creating texture swap chains, framebuffers, or depth buffers. The member arrays were uninitialized, yet deinitialization passed both swap-chain entries to the Oculus runtime. This could send invalid handles during plugin shutdown. Successfully created GL framebuffers and depth buffers were also not released.

## Fix

Initialize all resource handles to their zero values. Deinitialization now destroys only initialized handles, releases the GL objects, and clears each handle.

## Validation

- Build target testOculusResourceState — passed.
- Focused test testOculusResourceState — 4 passed, 0 failed.
- The Oculus SDK is not configured in the review environment, so the Oculus plugin itself could not be built here.
