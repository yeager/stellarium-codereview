# Reject invalid Remote Control location altitudes

Severity: Low

`LocationService::post("setlocationfields")` returned `ok` when the optional `altitude` parameter could not be converted to an integer. The request left the altitude unchanged, so clients could treat a failed field update as successful.

The handler now rejects a supplied altitude that is not an integer, while still allowing the field to be omitted. A regression test covers valid signed integers and invalid, fractional, empty, and out-of-range values.

Validation: `testRemoteControl` built with Qt 6.11.2 / GCC 15.3.0 and passed all 56 test entries.
