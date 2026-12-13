# Test HiPS reply cleanup

**Severity: Medium**

Patch 0375 cancels in-flight HiPS JSON requests when their tile is destroyed. This patch factors the teardown sequence into a small helper and tests that the reply is disconnected from the dying receiver before `abort()` emits `finished`, then deleted through Qt's deferred-delete mechanism.

## Validation

- `testNetworkReplyCleanup`: passed, including callback suppression, abort, and deferred deletion.
- `stelMain` built successfully with the helper used by `MultiLevelJsonBase`.
- `git diff --check`: passed.
