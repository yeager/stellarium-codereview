# Stop recursive file listing at symlink cycles

Severity: Low

Recursive `StelFileMgr::listContents()` followed directory symlinks without tracking visited directories. A symlink from a nested directory back to an ancestor caused repeated traversal until paths became too long. With a script file in the target directory, the result contained the same file under many invalid, ever-growing paths. `StelScriptMgr::getScriptList()` uses this traversal for script discovery.

The recursive walk now uses a queue and tracks each directory's canonical path. It visits a physical directory once while retaining relative paths for discovered entries.

A regression test creates a nested symlink to its ancestor and a script file. Before the fix, the returned set contained many spurious paths; after the fix, it contains only `example.ssc`. `testStelFileMgr` builds and passes all 17 test entries with Qt 6.11.2 / GCC 15.3.0.
