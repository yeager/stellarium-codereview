# Avoid quadratic sky-culture partition construction

Severity: Medium

Sky-culture partition data allows up to 360,000 grid lines. When a fine level followed by another level shared those angles, construction checked each candidate with `QList::contains()` against the earlier list. That made a valid custom partition such as `[360000, 1]` require quadratic comparisons while loading the sky-culture grid. The renderer only draws levels 0 through 3, but the loader also built any additional configured levels.

The loader now keeps previously used angles in a `QSet` for constant-time duplicate checks and discards levels past the four rendered levels. The validation test also rejects excessive level counts.

Validation: `stelMain` and `testStelSkyCultureSkyPartition` built with Qt 6.11.2 / GCC 15.3.0. All 4 QtTest entries passed. The test covers supported counts, invalid counts, and excess levels.
