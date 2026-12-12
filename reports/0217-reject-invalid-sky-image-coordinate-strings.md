# Reject invalid sky image coordinate strings

Severity: Medium

The string-coordinate overloads of `StelMainScriptAPI::loadSkyImage()` ignored parse failures from `getDecAngle()`. Malformed values could therefore be converted to unusable coordinates and the image request still emitted. The overloads now check every parsed value and reject declinations outside [-90°, 90°] before requesting the image.

The runtime regression invokes both string-coordinate overloads with a malformed longitude and confirms that neither request reaches image loading. The `stellarium` target builds successfully with this change.

Run `python3 tests/runtime/script-invalid-sky-image-coordinates.py` from this repository with `STELLARIUM_SOURCE_DIR` and `STELLARIUM_BUILD_DIR` set.
