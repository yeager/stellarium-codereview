# Default-construct the RTS2 network manager

**Severity: Low**

`TelescopeClientJsonRts2` stores `QNetworkAccessManager` by value, but its constructor passed `new QNetworkAccessManager` as the QObject parent. This allocated an unowned parent object for every RTS2 client; the value member removed itself from that parent during destruction, leaving the parent leaked.

Use the default constructor for the value member so it has no heap-allocated parent.

## Validation

- `TelescopeControl_Rts2` built successfully.
- `git diff --check`: passed.
