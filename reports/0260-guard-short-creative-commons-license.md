# Guard short Creative Commons license strings

**Severity: Medium**

## Finding

Sky culture license metadata beginning with `CC` is treated as a Creative Commons license. The description code then reads the second space-separated token without checking the list length. A one-token value such as `CC-BY` can access `QStringList::at(1)` out of range when the license description is rendered.

## Fix

Extract the Creative Commons code only when a second token exists. Keep `CC0` handling unchanged and return no additional license description for an incomplete code.

## Validation

Built `stelMain` and `testStelSkyCultureMgr` with Qt 6.11.2 and GCC 15.3.0. The test covers a normal `CC BY-SA 4.0` value, the one-token `CC-BY` case, and `CC0`; it passed. `git diff --check` passed.
