# 0442 — Honor AltAz script moves in other mount modes

**Severity: Medium**

`core.moveToAltAzi()` validates the requested coordinates and clears the current selection, then calls `StelMovementMgr::moveToAltAzi()`. That movement method returns immediately unless the active mount mode is AltAz. A script running with equatorial, galactic, or supergalactic mount mode selected therefore loses the selection and does not move the view.

The script API now uses the AltAz movement path in AltAz mode. In other mount modes, it converts the target and up vector to J2000 at call time and starts a J2000 movement. The API documentation describes this behavior.

## Validation

- Reproduced with the equatorial mount mode selected: the unpatched script logged that the call was ignored and ended at altitude 11.31°, azimuth 180° instead of the requested 30°, 45°.
- Compiled `StelMainScriptAPI.cpp`, updated the `stelMain` archive, and relinked Stellarium.
- Ran `tests/runtime/script-move-altazi-mount-mode.py`: PASS; final altitude was 30° and azimuth was 45°.
- Applied the patch to a clean copy of the preceding patch state.
