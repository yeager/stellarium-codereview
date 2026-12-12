# Recover MPC queries after empty results

## Finding

When the MPC query endpoint returns a response with the expected attachment headers but no parseable elements, `readQueryReply()` logs the condition and returns without re-enabling the import controls or displaying a result message. The countdown eventually restores the query field, but the source and import controls stay disabled. Temporary-file write failures take the same path, and the write result was unchecked.

## Fix

Check the query response write and flush results. For an empty or unreadable response, display “No objects found.” and re-enable the interface. The candidate page is still shown only when parsed objects exist.

## Validation

- Built `SolarSystemEditor-static` and `testSolarSystemEditor` with Qt 6.11.2 and GCC 15.3.0.
- `testSolarSystemEditor`: 12 passed, 0 failed.
- The existing suite does not exercise the MPC query dialog or network completion path. Validation of the specific UI state change is by control-flow review and successful compilation.
