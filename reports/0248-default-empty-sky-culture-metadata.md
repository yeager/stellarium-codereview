# Default empty sky culture metadata

Severity: Low

`ScmSCLoader::parseIndexJsonBasicFields()` accessed the first elements of the `classification` and `region` arrays without checking for empty arrays. An empty classification also left the corresponding enum uninitialized.

Initialize the description fields and handle empty arrays as `NONE`. Add a loader regression test for empty metadata arrays.

Validation: Before the fix, the regression test read classification value `32765` instead of `NONE`. After the fix, the test passed. `testScmSCLoader` built and all 3 QtTest entries passed with Qt 6.11.2 / GCC 15.3.0.
