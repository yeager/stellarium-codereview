# Snapshot satellite replies before aborting

**Severity: Medium**

`SatellitesImportDialog::abortDownloads()` iterated `activeDownloads` by index while aborting replies. Each `abort()` can synchronously emit `finished`; `receiveDownload()` then removes that reply from the same list. With three or more active sources, the list shrinks during iteration and a later index can be out of range.

Cancellation now moves the active replies into a local list and clears the shared list before aborting them. Reentrant completion callbacks therefore cannot mutate the list being traversed.

Validation: `Satellites-static` and `testSatelliteDownloadCancellation` built successfully. The focused CTest passed (1/1); its three fake replies emit `finished` synchronously from `abort()` and each is verified aborted and deleted.
