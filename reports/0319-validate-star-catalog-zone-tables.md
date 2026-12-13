# Validate star catalog zone tables

**Severity: High**

## Defect

`ZoneArray::create()` passed the catalog header's level to `StelGeodesicGrid::nrOfZones()` without validating it or checking that the zone-size table was present. The zone-count formula uses a signed shift; high levels can overflow it, while truncated files could trigger large allocations before the short read was detected.

## Fix

Reject levels above the safe range and zone tables whose declared entries do not fit in the remaining file before constructing a zone array.

## Validation

Added boundary tests for levels 2 and 13, unsupported and maximum unsigned levels, negative available size, and tables one byte short. Built `stellarium` and `testStarCatalogRecords`; all 10 tests in the executable passed.
