# Confine Sky Culture Maker archive extraction

**Severity: High**

The Sky Culture Maker converter joined archive member names directly to its extraction directory and opened the result for writing. A crafted archive containing a path such as `../../outside-file` could therefore overwrite a file outside the extraction directory when a user imported the archive. Archive validation checked only the MIME type.

Extraction now rejects absolute paths and parent components. It creates parent directories one component at a time, verifies each canonical path remains inside the extraction directory, and refuses to follow a destination symlink. Tests cover nested relative paths, traversal using slash and backslash separators, absolute paths, drive-qualified paths, and a symlinked parent; the symlink test confirms no outside directory is created.

Validation: built `SkyCultureMaker-static` and `testScmArchiveExtractionPath`; CTest passed (1/1). Enabling the optional archive converter for a full integration build stopped at configuration because `GettextPo` development files are unavailable, so `ScmConvertDialog.cpp` was not compiled in this environment.
