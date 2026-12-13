# Confine view asset requests to their directory

**Severity: High**

The landscape and sky-culture description endpoints append the caller's `path` to the current asset directory and pass the result to `APIServiceResponse::writeFile()`. That method opens and returns any existing file. A path containing `..` therefore allowed the Remote Control API to return files outside the selected landscape or sky-culture directory.

Both endpoints now resolve the requested file and its base directory to canonical paths. The file is returned only when it exists below the canonical base directory. This also rejects symlinks that resolve outside the asset directory. Invalid or out-of-directory paths use the existing file-not-found response.

Regression coverage checks a nested asset, a parent-directory path, an absolute external path, a missing file, and a symlink outside the asset directory when the platform supports creating it.

Validation: configured with `USE_PLUGIN_REMOTECONTROL=ON`, built `testRemoteControl` with Qt 6.11.2 and GCC 15.3.0, and ran CTest. The test passed (1/1); direct `testAssetPaths` execution passed (3 QtTest setup/test/cleanup cases).
