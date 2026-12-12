# Reject incomplete satellite update files

## Finding

`saveDownloadedUpdate()` ignored the byte count from `QFile::write()`. A short write could leave a truncated TLE catalog that still parsed successfully. The update then treated missing satellites as removals because no download or parse error had been recorded.

## Fix

Require the full payload to be written and flushed before assigning the file to its update source. On a short write, flush failure, or file-open failure, remove the partial file and mark the update as failed so automatic removal is disabled for that update cycle.

## Validation

- `testSatellites testCompleteSatelliteFileWrite` covers full, short, failed, and unflushed write results.
- The full `testSatellites` suite passes under Qt 6.11.2 (19 tests).
- `Satellites-static` builds successfully.
