# Handle empty Greek-name input

## Defect

`getGreekLetterByName()` indexed the final character after an unsuccessful map lookup. An empty string produced an index of -1 and crashed the process.

## Change

Return empty input before checking the final character.

## Verification

- The regression test called both `getGreekLetterByName("")` and `substituteGreek("")`. Before the fix, the first call terminated with SIGSEGV; both calls pass after the fix.
- All 57 CTest tests pass.
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.

No screenshot is needed for this string-input case.
