# Save observing-list JSON atomically

Severity: Medium

The observing-list dialog rewrote its persistent JSON files in place. Several paths truncated the existing file before writing, and the serializer write, flush, and close results were ignored. A failed or short write could leave the user's observing lists empty or invalid. Import and delete paths also updated the in-memory state before confirming persistence.

Add an atomic JSON file writer that replaces the destination only after a complete write and successful commit. Use it for observing-list saves, imports, migrations, deletions, and exports. Keep the current list unchanged when deleting if persistence fails.

Validation: `testStelJsonParser` passed all 7 QtTest entries, including successful serialization and a failed replacement case. `stelMain` built with Qt 6.11.2 / GCC 15.3.0. `git diff --check` passed.
