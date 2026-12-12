# Parse empty INI values

Severity: Low

`readStelIniFile()` required at least one character after `=`. A valid entry such as `empty=` was silently omitted from the settings map.

Allow an empty value and add a regression test for an empty value inside a section.

Validation: The regression test failed before the change because `group/empty` was absent. After the change, all 6 `testStelIniParser` QtTest entries passed with Qt 6.11.2 / GCC 15.3.0.
