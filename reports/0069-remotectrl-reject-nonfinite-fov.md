# Reject non-finite FOV values in Remote Control

## Defect

The Remote Control `fov` operation used `QString::toDouble(&ok)` and accepted any value for which `ok` was true. Qt accepts `nan` and `inf` as successful conversions. The handler then passed the value to `StelMovementMgr::zoomTo`; its FOV clamp uses comparisons that do not clamp NaN, allowing the invalid value to become the current field of view.

## Change

Parse the FOV through a finite-double helper and return HTTP 400 for NaN, positive or negative infinity, overflow, or invalid text. Finite values continue through the existing zoom path.

## Verification

- Confirmed with Qt 6.11.2 that `QString("nan").toDouble(&ok)` and `QString("inf").toDouble(&ok)` return `ok == true` and non-finite values.
- Built `testRemoteControl` with Qt 6.11.2 and GCC 15.3.0.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build -R '^testRemoteControl$' --output-on-failure`: passed.
- Added parser cases for finite values, NaN, both infinities, overflow and invalid text. Tests exercise the parser used by the endpoint; no HTTP-level request to `MainService` is included.

No screenshot is needed for this API validation change.
