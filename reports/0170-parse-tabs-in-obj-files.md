# Parse tabs in OBJ files

## Finding

The OBJ tokenizer split statements only on literal spaces. A valid OBJ file using tabs between its command and values was treated as unknown statements, so the file failed to load with no faces.

## Change

Treat ASCII whitespace as separators when tokenizing OBJ and MTL statements. Add a regression test that loads a triangle whose vertex and face records are tab-separated.

## Verification

- Reproduced the failure before the change: the tab-separated triangle was ignored and `StelOBJ::load()` returned false.
- Built `stelMain` and `testStelOBJ` with Qt 6.11.2 and GCC 15.3.0.
- `testStelOBJ`: 17 QtTest cases passed, including setup and cleanup.
- `git diff --check` passed.
