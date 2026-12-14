# Handle empty sky culture descriptions

**Severity: Medium**

`getSkyCultureEnglishName()` skipped blank lines without checking for end of file. An empty `description.md`, or one containing only blank lines, therefore kept the loop running forever while `makeCulturesList()` loaded cultures. Since the manager builds this list during construction, a malformed installed culture could stall startup.

The reader now detects a null `readLine()` result at EOF, logs the missing name, and returns the culture ID as a fallback. Regression tests cover empty and blank-only descriptions.

Validation: `testStelSkyCultureMgr` built successfully with Qt 6.11.2 and GCC 15.3.0. All five QtTest cases passed, including both new regressions. Temporary test data used the review repository's `.build-tmp/test-tmp` directory.
