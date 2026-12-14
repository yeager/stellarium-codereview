# Parse unnamed two-line element sets

**Severity: Medium**

## Defect

`Satellites::parseTleFile()` accepted TLE records only when a name line preceded the two orbital-element lines. CelesTrak's 2LE format omits that optional line, so valid records were discarded. Consecutive unnamed records also need a fresh record state between each pair.

## Fix

Accept a complete line 1 and line 2 pair without a title line and use `NORAD <catalogue number>` as its display name. Reset the parser state before the next unnamed pair.

## Validation

- Build target `testSatellites` — passed.
- Focused test `testParseUnnamedTwoLineElements` — 3 passed, 0 failed.
- Full `testSatellites` suite — 24 passed, 0 failed.
- CelesTrak documents 2LE as a format without a satellite name line: [GP Data Formats](https://celestrak.org/NORAD/documentation/gp-data-formats.php).
