# Save recent searches atomically

Severity: Low

`SearchDialog::saveRecentSearches()` opened its JSON file with `WriteOnly`, truncating the previous history before writing. It ignored the serializer and flush results, so an interrupted or short write could leave the recent-search file empty or invalid.

Write through `StelJsonParser::writeAtomically()` and log a warning if the replacement fails. The previous file remains available unless the complete replacement succeeds.

Validation: `stelMain` built with Qt 6.11.2 / GCC 15.3.0. `testStelJsonParser` passed all 7 entries, including the atomic writer's successful and failed replacement cases. `git diff --check` passed.
