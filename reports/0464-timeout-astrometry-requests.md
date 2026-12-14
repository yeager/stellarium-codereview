# Time out stalled Astrometry requests

**Severity: Low**

Astrometry login, image upload, and WCS download replies had no timeout. A server that left a response open could keep plate solving active indefinitely; the dialog only returned to an editable state after a reply or manual cancellation. Submission and job status requests already had timeouts.

These three requests now abort after 60 seconds. Their existing reply handlers report the resulting network error and restore the dialog state. A regression test uses a reply that never completes and verifies that the timeout aborts it.

Validation:

- `cmake --build . --target testPlateSolver NebulaTextures-static -j2` — passed.
- `QT_QPA_PLATFORM=offscreen ./testPlateSolver` — 9 passed, 0 failed.
