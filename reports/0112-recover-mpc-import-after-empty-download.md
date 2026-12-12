# Recover MPC import after an empty download

## Finding

After a successful HTTP response, `downloadComplete()` reads MPC elements from a temporary file. If the file cannot be opened, the write is incomplete, or the response contains no parseable elements, the handler still switches to the candidate page. It leaves the import controls disabled, so the user must discard the empty candidate view to try again.

## Fix

Check the temporary-file write and flush results. If no elements are parsed, keep the import page active and re-enable its controls. Only populate the candidate list and change pages when at least one element was parsed.

## Validation

- Built `SolarSystemEditor-static` and `testSolarSystemEditor` with Qt 6.11.2 and GCC 15.3.0.
- `testSolarSystemEditor`: 12 passed, 0 failed.
- The existing test target does not instantiate the MPC import dialog or exercise the download completion slot; the regression was identified from the handler control flow and the change is build-validated.
