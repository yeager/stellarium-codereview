# Own plugin extension objects

Severity: Low

## Finding

`StelModuleMgr::loadExtensions()` stores plugin extension objects in a raw `QObjectList`, but the Scenery3d extension factory returns an unparented `Scenery3dRemoteControlService`. The manager never deletes entries from the list, so this service is not destroyed with its owning manager and remains allocated until process termination.

## Fix

Assign the module manager as QObject parent for returned extensions that do not already have a parent. Existing parent ownership is preserved.

## Validation

Built the `stelMain` target successfully. The current test suite has no focused extension ownership test.
