# Clear OBJ state before opening a file

**Severity: Low**

## Defect

The filename overload of `StelOBJ::load` returned false when a file could not be opened but left a previously loaded model and `isLoaded()` state intact. The device overload clears the object before parsing, so the two overloads behaved inconsistently on failure.

## Fix

Clear the object before attempting to open or decompress the requested file.

## Validation

The regression test loaded a valid OBJ and then tried a missing path. Before the fix, the second call returned false while `isLoaded()` remained true and the old face remained. Afterward, the object is empty and unloaded. All 29 tests in `testStelOBJ` passed.
