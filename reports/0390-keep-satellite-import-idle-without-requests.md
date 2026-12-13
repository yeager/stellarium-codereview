# Keep satellite import idle when no requests start

**Severity: Medium**

`SatellitesImportDialog::getData()` entered its busy state and created a progress bar before checking whether any download request would start. With an empty or invalid update-source list, no reply could arrive to finish the operation. Canceling the local file picker also left the busy flag set, so later attempts were ignored.

The dialog now validates and normalizes source URLs before starting downloads, reports when none are usable, and sets its busy flag only after work is available.

Validation: the Satellites plugin library and `testSatelliteUpdateSchedule` built successfully. The focused source test passed, and CTest passed (1/1). A full dialog interaction test was not available in the GUI-less configuration.
