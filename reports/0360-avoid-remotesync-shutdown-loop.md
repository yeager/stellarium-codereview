# Avoid the RemoteSync shutdown loop

**Severity: Medium**

`SyncServer::stop()` iterated the live client list without advancing its iterator. If a peer socket was already unconnected while its removal callback was pending, `disconnectPeer()` emitted no signal and `stop()` repeatedly selected the same peer. Server shutdown could then hang indefinitely.

Iterate over a snapshot of the clients and notify the peer once when its socket is already unconnected. Guard the peer disconnect signal against duplicate delivery.

## Validation

- A local TCP regression test simulates an unconnected peer whose removal notification has not run. The old implementation hit the CTest timeout (5 seconds).
- `testRemoteSyncServerStop`: passed with the fix.
- `git diff --check`: passed.
