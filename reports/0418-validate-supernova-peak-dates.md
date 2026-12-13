# Validate supernova peak dates

**Severity: Medium**

The Supernovae loader added each `peakJD` to the date list before validating the corresponding object. A JSON value such as `1e308` is accepted as a finite double and later reaches `StelUtils::getDateFromJulianDay()`, which converts it to `long` and performs date arithmetic outside the supported range. This can produce undefined conversion and overflow when the Historical Supernovae list is built.

Supernova objects now reject missing or unsupported peak dates. Only initialized objects are added to the date list and catalog count.

Regression coverage parses `1e308` from JSON and rejects it, along with missing, non-numeric, NaN, infinite, and out-of-range dates. Validation: built `Supernovae-static` and `testSupernovaPeakDate` with Qt 6. CTest passed (1/1).
