# Guard INDI coordinate vector access

**Severity: High**

## Defect

INDI devices can become connected before publishing `EQUATORIAL_EOD_COORD`. `TelescopeClientINDI::hasKnownPosition()` treated connection as proof that coordinates were available. `INDIConnection::position()` then dereferenced the missing number property. A local regression test reproduced a SIGSEGV in `INDIConnection::position()` for a connected device without that property.

## Fix

Require a valid `EQUATORIAL_EOD_COORD` number property with at least two values before reading or writing right ascension and declination. Report a known position only when that pair exists. Validate before changing the `ON_COORD_SET` switches.

## Validation

The regression test covers a missing property, a one-value vector, and a complete coordinate pair. It reproduces SIGSEGV without the fix. With the patch, all seven `testINDIConnection` cases pass. The target was built with Qt 6.11.2 and GCC 15.3.0 from the local source reconstruction through patch 0394; no later patch changes the INDI connection files.
