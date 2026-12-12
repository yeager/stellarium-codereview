# Protect satellite records from partial CSV updates

Severity: High

The CSV importer skipped rows with missing fields, invalid identifiers or unparseable values, then returned success if any other row parsed. The update handler treated the incomplete catalog as authoritative. With automatic removal enabled, existing satellites omitted because of malformed or truncated rows could be deleted.

Return a parse failure when any CSV row cannot be converted. Keep successfully parsed rows available for updates; the existing error path disables automatic removal for the affected update. Local file imports use the same parse result.

A regression row with one valid record and a truncated second record failed before the fix and passes after it. The `testSatellites` target builds, and all 25 tests pass under Qt 6.11.2.
