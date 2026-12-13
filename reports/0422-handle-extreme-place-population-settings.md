# Handle extreme place population settings

**Severity: Low**

Object Visibility reads `place_labels_minimum_population` from QSettings and selects the nearest supported threshold. The calculation subtracted two `int` values before calling `std::abs`; a saved value of `INT_MIN` overflows during subtraction and invokes undefined behavior.

The distance is now calculated in `long long`. Regression coverage checks `INT_MIN`, `INT_MAX`, an exact threshold, and a value between thresholds.

Validation: built `ObjectVisibility-static` and `testPlaceLabelPopulation` with Qt 6. CTest passed (1/1).
