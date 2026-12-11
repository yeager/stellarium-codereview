# Ignore Enter on an empty text UI enum

## Defect

`TuiNodeEnum` permits an empty item list and sets `currentIdx` to zero when its default value is absent. After entering edit mode, pressing Enter emits `stringList.at(currentIdx)`, which accesses index zero of the empty list and triggers Qt's out-of-range assertion.

## Change

Emit the selected value only when `currentIdx` is within the item list. Enter remains handled when the list is empty, with no value emitted.

## Verification

- `testEnterWithEmptyItems` exercises Enter-to-edit followed by Enter-to-submit and verifies that no value is emitted.
- `cmake --build /tmp/stellarium-review-build --target testTuiNodeEnum -j4` passed.
- `QT_QPA_PLATFORM=offscreen /tmp/stellarium-review-build/plugins/TextUserInterface/src/testTuiNodeEnum` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` passed all 45 test executables.
