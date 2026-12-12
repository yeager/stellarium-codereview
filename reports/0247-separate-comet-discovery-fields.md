# Separate comet discovery fields in INI output

Severity: Medium

The MPC import writer emitted each comet discovery field without a line ending. When more than one field was present, entries such as `discovery` and `discoverer` were concatenated into one INI line and could not be loaded as separate settings.

Terminate each emitted discovery field with a newline.

Validation: Built `testSolarSystemEditor`; all 8 QtTest entries passed with Qt 6.11.2 / GCC 15.3.0.
