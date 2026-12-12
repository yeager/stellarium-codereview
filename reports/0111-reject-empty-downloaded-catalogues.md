# Reject empty downloaded catalogues

## Finding

The catalogue download validator accepted an empty object at the expected root key, for example `{"stars":{}}`. Each affected loader clears its current objects before iterating the downloaded map, so this response empties the displayed catalogue even though the payload is not useful catalogue data.

## Fix

Reject an empty root catalogue object before creating the atomic replacement. The existing file remains unchanged and the download handler reports `DownloadError`.

## Validation

- Extended `testCatalogDownload` to verify an empty root leaves the existing file unchanged. The test passes: 3 passed, 0 failed.
- Rebuilt the shared helper's six dependent static plugins and the test target with Qt 6.11.2 and GCC 15.3.0.
