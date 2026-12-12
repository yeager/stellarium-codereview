# Select the newest TLE when sources overlap

## Finding

The TLE and CSV import paths merged duplicate satellite IDs using source order and the auto-add flag. A stale record from an auto-add source could replace a newer element set, while a newer record from a non-auto-add source could be discarded.

## Change

Compare valid TLE epochs when merging duplicate IDs and retain the newest element set. Preserve the auto-add flag if any source sets it. For equal epochs, prefer the auto-add source. Invalid candidate epochs do not replace existing entries.

## Validation

Built `Satellites-static` and `testSatellites` with Qt 6.11.2. All 20 satellite tests passed, including epoch ordering and invalid epoch cases.
