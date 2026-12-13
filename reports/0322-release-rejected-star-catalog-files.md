# Release rejected star catalog files

**Severity: Low**

## Defect

`ZoneArray::create()` allocated its `QFile` with `new`, then returned on malformed headers, unsupported formats, invalid epochs, and other failures without deleting it. Repeated attempts to load rejected catalogs leaked one file object per attempt.

## Fix

Keep the file under `std::unique_ptr` while parsing. Transfer ownership to the zone array only after construction, and release the file from the zone array destructor on both successful and failed initialization.

## Validation

Added a test for rejecting a truncated catalog header. Built `stellarium` and `testStarCatalogRecords`; the test passed under Valgrind with definite leaks treated as errors.
