# Parse quoted fields in satellite CSV files

**Severity: Medium**

`Satellites::parseCsvFile()` split each data row at every comma. A valid quoted `OBJECT_NAME` containing a comma therefore produced the wrong number of columns and caused the record, or the whole file, to be rejected. Quoted fields may also contain line breaks and escaped double quotes.

The parser now recognizes quoted fields, doubled quote escapes, embedded line breaks, and record boundaries. A regression test parses a satellite whose quoted name contains both a comma and a line break.

Validation:

- `cmake --build . --target testSatellites -j2` — passed.
- `QT_QPA_PLATFORM=offscreen ./testSatellites testParseCsvQuotedCommaInObjectName` — passed.
- `QT_QPA_PLATFORM=offscreen ./testSatellites` — 23 passed, 0 failed.
