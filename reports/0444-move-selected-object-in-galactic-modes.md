# 0444 — Move selected objects in Galactic mount modes

**Severity: Medium**

`core.moveToSelectedObject(duration, shift)` handles equatorial mode separately and sends every other shifted move to `StelMovementMgr::moveToAltAzi()`. That method ignores calls unless the active mount mode is AltAz. In Galactic or Supergalactic mode, a nonzero dome offset therefore leaves the view unchanged. The zero-offset path works.

The API now uses the AltAz movement path only in AltAz mode. In other modes, it converts the shifted target and up vector to J2000 at call time and starts a J2000 movement. The API documentation describes this behavior.

## Validation

- Reproduced in Galactic mode with `core.moveToSelectedObject(0.2, 5)`: the unpatched call logged that it was ignored and the view remained at RA 78.3683°.
- Compiled `StelMainScriptAPI.cpp`, updated the `stelMain` archive, and relinked Stellarium.
- Ran `tests/runtime/script-shifted-selected-object-mount-mode.py`: PASS.
- Applied the patch to a clean copy of the preceding patch state.
