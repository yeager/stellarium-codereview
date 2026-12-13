# Compare HiPS versions without overflow

**Severity: Low**

`HipsSurvey::getAllsky()` compared the provider-supplied `hips_version` by multiplying its major component by 100. A valid integer component such as `21474837` overflows signed `int`, causing undefined behavior while loading remote survey metadata.

The comparison now parses nonnegative components as `qlonglong` and compares them directly against the 1.4 cutoff. Invalid components leave the existing Allsky loading path available.

Validation: UBSan reproduced signed overflow for `21474837.0` in the old expression. `testHipsPropertyLine` built successfully and CTest passed (1/1), including 1.3, 1.4, 2.0, oversized, malformed, and negative-component cases.
