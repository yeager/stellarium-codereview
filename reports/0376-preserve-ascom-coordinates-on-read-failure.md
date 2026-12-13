# Preserve ASCOM coordinates when a property read fails

**Severity: Medium**

`ASCOMDevice::getCoordinates()` logged failed `RightAscension` or `Declination` COM property reads, then read `dblVal` from the corresponding `VARIANT` anyway. The uninitialized value could be passed to coordinate conversion and used for the telescope marker. A failure of only one property also risked combining values from different reads.

Read both values into temporary variables and update the stored coordinate pair only after both COM calls succeed. On either failure, return the last complete pair.

## Validation

- `testASCOMCoordinateRead`: passed for successful reads, RA failure, and Dec failure.
- `git diff --check`: passed.
- The ASCOM device source could not be compiled here because this environment is Linux and lacks the Windows COM/ASCOM toolchain.
