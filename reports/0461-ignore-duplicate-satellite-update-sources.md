# Ignore duplicate satellite update sources

**Severity: Low**

The update source list accepted the same URL more than once. Each reply was then matched by URL and assigned to the first matching source entry. A second successful reply could overwrite that entry's file pointer, leaving another entry empty and causing the update to be marked as failed.

The source parser now keeps only the first entry for each URL. Its `addNew` setting is retained, so duplicate entries do not launch redundant requests or collide during reply handling. A regression test covers duplicate URLs with different prefixes.

Validation:

- `cmake --build . --target testSatelliteUpdateSchedule -j2` — passed.
- `QT_QPA_PLATFORM=offscreen ./testSatelliteUpdateSchedule` — 8 passed, 0 failed.
