# Fall back from invalid star catalog configuration

**Severity: Medium**

## Defect

`StarMgr` parsed the user-writable `starsConfig.json` during application initialization without handling parse errors. Malformed JSON could stop startup before star catalogs loaded.

## Fix

Validate the configuration object and catch parse errors. When the saved file is invalid, load the installed default configuration in memory and leave the user file unchanged. The version-migration reload also checks its parse result.

## Validation

Built `stellarium` and `testStarCatalogConfigParser`. The focused test passed 4 test cases covering a valid configuration, malformed JSON, unexpected root types, and missing or wrongly typed members.
