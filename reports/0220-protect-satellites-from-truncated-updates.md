# Protect satellite records from truncated updates

Severity: High

The TLE file parser returned success when it found any complete record, even if a later record ended after line 1. Update processing then treated the incomplete file as complete. With automatic removal enabled, existing satellites absent from the partial file could be deleted. Local file updates also ignored parser and file-open failures, so they could allow the same removal behavior.

Return a parse failure when a TLE record is incomplete. Propagate local-file parse and open errors to the update handler so it disables automatic removal for that update. Successfully parsed records remain available for update.

A regression row with one valid TLE followed by a line 1 without line 2 failed before the fix and passes after it. The `testSatellites` target builds, and all 24 tests pass under Qt 6.11.2.
