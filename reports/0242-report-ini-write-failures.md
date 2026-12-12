# Report INI write failures

Severity: Medium

`writeStelIniFile()` ignored every return value from `QIODevice::write()` and always returned `true`. A failed or short write therefore appeared successful to its caller, including through the custom `QSettings` format, which can hide a failed settings save.

Check each encoded line write and return `false` when the device does not accept the complete line. Add a regression test using a read-only `QBuffer`.

Validation: Before the fix, the regression test failed because the writer returned `true` after the buffer rejected the write. After the fix, all 5 `testStelIniParser` QtTest entries passed with Qt 6.11.2 / GCC 15.3.0. Qt documents the custom `QSettings::WriteFunc` as returning success status.
