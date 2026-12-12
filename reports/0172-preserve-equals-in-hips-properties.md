# Preserve equals signs in HiPS properties

## Finding

The parser for downloaded HiPS properties split each line on every `=` and accepted only lines with exactly two parts. It therefore discarded valid properties when their value contained an equals sign. The IVOA HiPS specification allows free-text values and says the key/value form is `keyword = value` ([HiPS 2.0, section 4.4.1](https://ivoa.net/documents/HiPS/20260501/WD-HiPS-2.0-20260501.html)).

## Change

Split property lines at the first equals sign and preserve the remainder as the value. Use the same parser for HiPS list entries. Add tests for values with equals signs, spacing and invalid lines.

## Verification

- Built `stelMain` and `testHipsPropertyLine` with Qt 6.11.2 and GCC 15.3.0.
- `testHipsPropertyLine`: 5 QtTest cases passed, including setup and cleanup.
- `git diff --check` passed.
