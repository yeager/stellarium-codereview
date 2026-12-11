# 0028 — Reject malformed object module identifiers

[Patch](../patches/0028-core-reject-malformed-object-module-ids.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`StelObjectMgr::listAllModuleObjects()` splits an identifier containing a colon and then reads the first two parts without checking their count. A malformed identifier can make the list access invalid. The method is called by the Search dialog and the Remote Control object-list service.

Return an empty result for identifiers that do not contain exactly two nonempty parts. Valid module and subset identifiers continue through the existing lookup. Add a direct Qt unit test for four malformed shapes and register it with CTest.

The new test crashes in the original implementation at `listAllModuleObjects()`. It passes with the guard. The full build and all 36 test executables pass.

## Files

- [src/core/StelObjectMgr.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelObjectMgr.cpp)
- [src/CMakeLists.txt](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/CMakeLists.txt)
- `src/tests/testObjectModuleIds.cpp` (new test)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testObjectModuleIds"
```

Evidence:

- [Original implementation: crash stack excerpt](../evidence/runtime-tests/before-object-module-ids.log)
- [Guarded implementation: passing test](../evidence/runtime-tests/after-object-module-ids.log)
- [Full test suite](../evidence/ctest.log)

All 28 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Limits

The regression calls the public method directly. It does not start the Remote Control service or exercise network behavior.
