# Delete finished satellite download replies

**Severity: Low**

`Satellites::saveDownloadedUpdate()` handled each completed reply but never scheduled it for deletion. The network manager parents replies to itself, so successful and failed downloads remained allocated until the plugin was destroyed. Repeated updates accumulated one reply per configured source per run.

Schedule the reply for deferred deletion when the callback starts. The callback can still read its data and error details until it returns, and both success and failure paths are covered.

## Validation

- `Satellites-static` built successfully.
- `git diff --check`: passed.
