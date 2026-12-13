# Bind location permission callbacks to the manager lifetime

**Severity: High**

On Qt 6.6 and later, `StelLocationMgr::locationFromIP()` requests precise and then approximate location permission with callbacks that capture `this`, but the requests had no QObject context. If the manager is destroyed while a platform permission request is pending, Qt could invoke a callback that accesses the destroyed manager.

Both permission requests now use `StelLocationMgr` as their callback context. Qt drops a pending callback when that context is destroyed.

Validation: `stelMain` built successfully with Qt 6.11.2. The platform permission prompt and manager-destruction sequence were not exercised in this build environment.
