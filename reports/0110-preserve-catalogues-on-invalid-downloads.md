# Preserve catalogues when downloads are invalid

## Finding

Six update handlers remove the existing catalogue before opening a replacement. They ignore open and write failures and mark the update complete. A malformed response can also replace a working catalogue with invalid JSON, after which catalog loading returns an empty map.

## Fix

Validate that the response is a JSON object with the expected top-level catalogue object. Write it through `QSaveFile` and commit only after the full payload is written. On validation or I/O failure, retain the previous file and report `DownloadError`.

Applied to Exoplanets, Meteor Showers, Novae, Pulsars, Quasars and Supernovae.

## Validation

- `testCatalogDownload`: 3 passed, 0 failed. It verifies malformed JSON and a missing catalogue root leave the existing file unchanged, and valid data replaces it.
- Built `testCatalogDownload` and all six affected static plugin libraries with Qt 6.11.2 and GCC 15.3.0.
- The test covers JSON validation and atomic replacement through the shared helper; it does not instantiate the plugin download handlers.
