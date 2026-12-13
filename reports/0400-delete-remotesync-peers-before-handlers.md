# Delete RemoteSync peers before message handlers

**Severity: Medium**

`SyncServer` stopped connected peers asynchronously, then deleted its message handlers in the destructor. A peer can still have socket callbacks queued while its copied handler map points to those freed handlers. Server peers also had no QObject parent, so peers removed from the client list during shutdown could outlive the server.

Server peers are now parented to `SyncServer`. Its destructor deletes all child peers after stopping the listener and before deleting handlers; peer destruction closes each socket synchronously.

Validation: `RemoteSync-static` and `testRemoteSyncServerStop` built successfully. CTest passed (1/1). The regression keeps a local client connected while destroying the server and verifies that the peer and server socket are destroyed before the client disconnect completes.
