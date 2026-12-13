# Emit TUI boolean changes once

**Severity: Low**

## Defect

The `1`/`Y`/`T` and `0`/`N`/`F` keys emitted `setValue` twice for one input. TUI boolean controls therefore called their setter twice.

## Fix

Emit the state change once for each explicit boolean key.

## Validation

Added `testTuiNodeBool`, which checks the signal count and value for both true and false input. Before the fix, the test observed two signals for `Y`. After the fix, the test passed in the debug build.
