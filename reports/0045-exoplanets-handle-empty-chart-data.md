# Handle empty Exoplanets chart data

## Finding

`ExoplanetsDialog::drawDiagram()` removes nonpositive values when either axis is logarithmic, then calls `std::minmax_element()` on the remaining points without checking whether any remain. If the selected data contain no positive values on a logarithmic axis, or the catalog has no usable points, the returned end iterators are dereferenced. A Qt debug-mode reproduction of this path segfaulted.

## Change

The chart range calculation now reports whether points are available. When none remain, the chart uses finite defaults: 0–1 for linear axes and 1–10 for logarithmic axes. User-entered axis limits continue to override these defaults.

## Validation

- `testExoplanetChartRange`: 4 passed, including empty input and normal range calculations.
- Exoplanets plugin target compiled successfully.
- Full CTest suite: 41/41 passed.
- Before-fix Qt debug-mode reproduction of empty-range dereference: segfault, exit status 139.

The regression tests cover the range helper and the plugin build. The dialog was not automated with an empty live catalog.
