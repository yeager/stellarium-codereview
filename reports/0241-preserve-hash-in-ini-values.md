# Preserve hash characters in INI values

Severity: Medium

The INI reader removed every `#` and the rest of its line. This truncated values that contain a hash, such as `value#suffix`, before they were stored. It also prevented round-trip preservation of such settings.

Treat `#` as an inline comment marker when it follows whitespace. Preserve hashes embedded in values. Add a parser regression test for both forms.

Validation: The regression test failed before the fix (`value#suffix` was read as `value`). After the fix, `testStelIniParser` passed all 4 QtTest entries with Qt 6.11.2 / GCC 15.3.0.
