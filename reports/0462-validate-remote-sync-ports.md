# Validate RemoteSync port values

**Severity: Low**

RemoteSync converted CLI and saved port values to `quint16` without checking their range. For example, `--syncPort 65537` wrapped to port 1, while 65536 wrapped to 0. The setters accepted the same invalid values.

A shared range check now accepts only ports 1 through 65535. Invalid CLI values do not start a client or server; invalid settings and setter calls are ignored, preserving the configured default/current port. Regression tests cover the range boundaries.

Validation:

- `cmake --build . --target testRemoteSyncPort RemoteSync-static -j2` — passed.
- `QT_QPA_PLATFORM=offscreen ./testRemoteSyncPort` — 4 passed, 0 failed.
