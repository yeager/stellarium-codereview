# Bound aircraft angle normalization

**Severity: High**

Planes accepts aircraft track values from its live data providers without limiting their magnitude. `AircraftObject` normalized degrees and longitude radians by repeatedly adding or subtracting one revolution. For a finite track such as `1e308`, subtracting 360 does not change the floating-point value, so extrapolating that aircraft never returns and stalls the render thread. A sufficiently large speed can also produce a longitude too large for the loop to reduce.

The repeated loops are replaced with `std::fmod` and `std::remainder`; nonfinite inputs map to zero. Regression coverage checks huge finite values, negative headings, and nonfinite inputs.

Validation: built `Planes-static` and `testAircraftAngleNormalization` with Qt 6. CTest passed (1/1).
