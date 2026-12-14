# Check Sky Culture Maker archive writes

**Severity: Low**

## Defect

The optional Sky Culture Maker converter ignored write and flush failures while extracting archive entries. A short write or full disk could leave a partial file while extraction continued as if it had succeeded.

## Fix

Write each decompressed chunk completely, stop on a failed write, and check the file flush before accepting the entry.

## Validation

Added tests for partial writes and failed writes to the archive-entry writer. `testScmArchiveExtractionPath` built and passed (7/7). The optional converter was disabled in the current CMake configuration, so `ScmConvertDialog.cpp` was not compiled.
