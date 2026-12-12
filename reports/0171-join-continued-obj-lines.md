# Join continued OBJ lines

## Finding

The OBJ loader parsed each physical line as a complete record. A valid record continued with a trailing backslash was therefore rejected or ignored. The Library of Congress format description notes that long OBJ lines may be continued this way ([Wavefront OBJ format](https://www.loc.gov/preservation/digital/formats/fdd/fdd000507.shtml)).

## Change

Join physical lines ending in a backslash before tokenizing the OBJ record. Reject a file that ends while a continued record is still pending. Add a regression test for a face split across two lines.

## Verification

- Reproduced the failure before the change: the continued face was rejected.
- Built `stelMain` and `testStelOBJ` with Qt 6.11.2 and GCC 15.3.0.
- `testStelOBJ`: 18 QtTest cases passed, including setup and cleanup.
- `git diff --check` passed.
