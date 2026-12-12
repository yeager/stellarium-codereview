# Skip non-finite Exoplanet chart points

**Severity: Low**

## Finding

Exoplanet host-star values are converted from QVariant data and can be NaN when a source field contains the string `nan`. The non-log chart path appended every value without checking finiteness. Non-finite points then reached Qt Charts and the chart range calculation.

## Fix

Skip points unless both coordinates are finite before adding them to a chart series.

## Validation

- A Qt 6.11.2 reproduction confirms a QVariant string `nan` converts to a NaN double.
- `testExoplanetChartRange` verifies finite points pass and NaN/infinity points fail the filter.
- The test target, Exoplanets plugin, and full `stellarium` target build successfully.
- See [before reproduction](../evidence/runtime-tests/before-exoplanet-nonfinite-chart.txt) and [after validation](../evidence/runtime-tests/after-exoplanet-nonfinite-chart.txt).
