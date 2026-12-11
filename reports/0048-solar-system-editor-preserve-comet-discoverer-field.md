# Preserve discoverer names in comet cross-reference records

## Finding

`initCometCrossref()` reads the discoverer from field 6 after splitting each bundled record on `|`. The `C/1972 E1` record contains an empty field before `W.A. Bradfield`, placing the discoverer in field 7. The loader therefore drops that name, and comet imports using this cross-reference lack the discoverer metadata.

## Change

The parser now validates the required fields and collects non-empty discoverer fields after the discovery date. Empty fields no longer hide a later discoverer value.

## Validation

- `testCometDiscoveryRecordWithEmptyField` passes using the bundled `C/1972 E1` record.
- SolarSystemEditor plugin and `testSolarSystemEditor` targets build successfully.
- `testSolarSystemEditor`: 11/11 passed.
- Full CTest suite: 41/41 passed.
