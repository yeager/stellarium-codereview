# Do not stop star search at an unrelated QHash key

Severity: Low

Star designation search treated its `QHash` indexes as if their keys were sorted. When a key with a different first character appeared during iteration, the scan stopped. `QHash` iteration order is unspecified, so later matching designations could be omitted from star search autocomplete. The same assumption affected scientific, extra, variable-star, and WDS designation indexes, in both case variants.

The search now scans each index and filters matching keys without relying on iteration order. A focused regression test constructs a query from the observed hash iteration order, confirms that the former early-exit loop misses a match, and checks that the new helper returns all matching keys.

Validation: `stelMain` and `testStarSearchIndex` built with Qt 6.11.2 / GCC 15.3.0. All 3 QtTest entries passed. The test reproduces the failure condition against the legacy loop.
