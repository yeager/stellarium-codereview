# Bound RemoteSync message payloads

## Finding

`SyncRemotePeer::receiveMessage()` passed the socket's shared `QDataStream` to each message handler. Variable-length fields such as strings and lists could therefore read past the declared message body and consume bytes from the next frame. Extra bytes at the end of a payload were also silently accepted.

## Change

Read each declared payload into its own byte array and deserialize it through a bounded stream. Reject payloads that cannot be read completely or that handlers do not consume in full. Add tests for payload isolation, truncated reads and unconsumed bytes.

## Verification

- Built `RemoteSync-static`, `stelMain` and `testRemoteSyncPayload` with Qt 6.11.2 and GCC 15.3.0.
- `testRemoteSyncPayload`: 5 QtTest cases passed, including setup and cleanup.
- `git diff --check` passed.
