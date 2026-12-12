# Reject partial satellite downloads

**Severity: Medium**

## Finding

`SatellitesImportDialog::receiveDownload()` ignored the byte count from `QTemporaryFile::write()` and added the file to the import list even when the downloaded response was only partly saved. The import could then parse an incomplete TLE catalog as a successful download.

## Fix

Write until the full response is stored, reject a write that makes no progress, and add the temporary file to the import list only after the write and flush succeed.

## Validation

Added tests for segmented writes and a device that accepts no data. Built `Satellites-static` and `testSatelliteDownloadWriter`; all four test cases passed, including CTest.
