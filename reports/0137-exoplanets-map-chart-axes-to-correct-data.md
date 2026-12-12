# Map exoplanet chart axes to the correct data

## Finding

The Exoplanets dialog exposes axis values 0 through 14. The module aggregates eccentricity at index 0 and the other fourteen series at indices 1 through 14, but `getExoplanetsData()` omitted index 0 and returned eccentricity for every unsupported index. As a result, every chart axis displayed the next quantity's data; the eccentricity axis displayed semi-major axis values.

## Change

Add an explicit, testable mapping for all fifteen chart quantities. Return an empty list for unsupported axis indices.

## Validation

Built the Exoplanets static plugin and `testExoplanetChartData` with Qt 6.11.2. The regression test passed for every valid index and both out-of-range boundaries. `git diff --check` passed.
