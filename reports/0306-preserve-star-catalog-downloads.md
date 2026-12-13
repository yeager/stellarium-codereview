# Preserve installed star catalogs during downloads

**Severity: Medium**

## Defect

Star catalog downloads opened the destination with `QFile::WriteOnly`, truncating an existing catalog before the replacement was complete. Chunk write results were ignored. A failed, short, or corrupt download could therefore destroy the installed file or leave an incomplete catalog.

## Fix

Stream chunks to `QSaveFile` and handle partial writes. Compute the catalog MD5 while receiving data, compare it with the configured checksum before committing, and discard the temporary file on network, write, or checksum failure.

## Validation

Built `testCatalogDownload` and `stellarium`. The test executable passed 6 tests, covering partial writes, cancellation preserving an existing file, checksum matching, and existing JSON catalog validation.
