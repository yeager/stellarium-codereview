# Reject malformed anonymous MPC comet names

## Defect

`readMpcOneLineCometElements()` treats any nine-character name without a periodic number or `A/` prefix as an anonymous comet name. It then reads the second slash-separated component without checking that the name contains a slash. A matching MPC record with the name `123456789` reaches `QStringList::at(1)` with a one-element list and aborts in Qt.

## Change

Validate the anonymous-name shape before accessing its second component. Names that do not contain exactly two non-empty slash-separated components are rejected as invalid records. Existing valid anonymous names retain their translated display name.

## Verification

- A standalone reproduction using the production MPC regular expression matched a complete record with `123456789` and triggered Qt's out-of-range assertion at index 1.
- `testAnonymousMpcCometName` checks malformed, valid, and excluded `A/` names through the validation helper used by the parser.
- `cmake --build /tmp/stellarium-review-build --target testSolarSystemEditor -j4` passed.
- `QT_QPA_PLATFORM=offscreen /tmp/stellarium-review-build/plugins/SolarSystemEditor/src/test/testSolarSystemEditor testAnonymousMpcCometName` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` passed all 43 tests.

The full parser regression is covered at the name-validation boundary; the original failure was reproduced separately with the same record grammar because this guiless test target does not initialize Stellarium's module manager.
