# Reject invalid packed comet designations

## Finding

`unpackCometIAUDesignation()` reads captured regex groups without checking whether the packed designation matched. An empty string reaches `captured(1).at(0)` and crashes the release build with SIGSEGV. The function documentation promises an empty result for invalid designations.

## Change

The function now returns an empty string when the packed designation does not match the seven-character format. The length assertion was removed so invalid input follows the documented return behavior in debug builds as well.

## Validation

- Before the fix, `testUnpackingComets` with an empty designation reproduced a SIGSEGV in `unpackCometIAUDesignation()`.
- `testUnpackingComets` passes for empty, invalid, and valid designations after the fix.
- SolarSystemEditor and its test target build successfully; all 11 plugin tests pass.
- Full CTest suite: 41/41 passed.
