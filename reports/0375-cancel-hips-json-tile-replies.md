# Cancel replies when HiPS JSON tiles are destroyed

**Severity: Medium**

`MultiLevelJsonBase` starts remote JSON requests through the app-wide network manager. Its destructor left the reply running and retained by that manager. The reply's `finished` handler targets the tile, so Qt disconnects the handler when the tile is destroyed; the completed reply then remains allocated until the manager is destroyed. Rapid view changes can leave unused downloads and replies accumulating.

Disconnect the tile callback before aborting the request, then schedule the reply for deletion. Disconnecting first prevents `abort()` from invoking `downloadFinished()` while the tile is being destroyed.

## Validation

- `stelMain` built successfully.
- `git diff --check`: passed.
- The complete patch-series verifier checks ordered application.
- No dedicated runtime test currently covers destroying a HiPS JSON tile during a delayed network response.
