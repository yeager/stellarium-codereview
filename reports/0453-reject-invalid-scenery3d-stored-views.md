# 0453 — Reject invalid Scenery3d stored views

**Severity: Medium**

Scenery3d loads saved view coordinates and field-of-view values without checking finiteness. It also marks any present `JD` field as relevant even when conversion fails. Applying such a view can pass non-finite position, time, or direction values into the scene and camera.

Stored-view loading now skips records with non-finite position or view values, or an invalid/non-finite Julian date.

## Validation

- Confirmed with Qt 6.11.2 that `nan` converts to a non-finite double and the existing vector string constructors preserve such values.
- Compiled `SceneInfo.cpp` and rebuilt the Scenery3d static library.
- Compiled and ran `testStoredViewValidation`: PASS, 4 test cases covering finite views and non-finite position, view-angle, and Julian-date values.
