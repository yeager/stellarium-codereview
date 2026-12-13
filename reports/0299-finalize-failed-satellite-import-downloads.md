# Finalize failed satellite import downloads

**Severity: Medium**

`SatellitesImportDialog::receiveDownload()` counted each completed reply, but returned immediately when a request failed or returned an empty body. The common completion code therefore did not run when the last reply failed: the progress bar remained active, `isGettingData` stayed true, and the reply was not scheduled for deletion. The import dialog could not start another download until Stellarium restarted.

Failed replies now continue through the shared completion and cleanup path. The temporary file is also deleted if it cannot be opened.

## Validation

- Reproduced by tracing the final failed reply through `receiveDownload()`: its early return bypassed both batch finalization and `deleteLater()`.
- Built `testSatellites` and `stellarium`.
- Full `testSatellites`: 27 passed, 0 failed.
- The GUI callback requires the initialized Stellarium GUI and network manager; this test target does not initialize them, so no direct callback regression test was added.
