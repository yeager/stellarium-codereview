# Unregister module properties on unload

Severity: Medium

## Finding

`StelModuleMgr::registerModule()` registers a module's `Q_PROPERTY` values with `StelPropertyMgr`. `unloadModule()` deleted the module without removing those entries. Each `StelProperty` kept a raw pointer to its target, so later property reads or writes could access a destroyed module. The stale IDs also blocked a module with the same name from being registered again.

## Fix

Unregister the module's properties before deleting or detaching it. Remove their IDs and the object-name registration, and make retained `StelProperty` handles inactive. `QPointer` guards the target, and inactive handles return an invalid value or reject writes.

## Validation

`testStelPropertyMgr` passes. It verifies property removal, safe use of a retained handle after the target is destroyed, and registration of a replacement object with the same name. The core library and test target compile.
