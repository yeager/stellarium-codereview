# Reject nonpositive CCD binning

**Severity: High**

The Oculars CCD model accepted binning values from settings and its setters without validation. When the CCD crop pixel grid was enabled, `Oculars::drawSensorFrameAndOverlay()` divided overlay dimensions by `binningX()` and `binningY()`. A zero value therefore caused integer division by zero and terminated the process.

CCD binning is now normalized to at least 1 when set or copied from another QObject. This preserves a positive value for settings loads and table-model copies before the values reach the drawing code.

A small UBSan reproduction of the overlay's integer division reports division by zero for binning 0. Regression coverage checks normalization of zero, negative, minimum integer, and valid positive values.

Validation: built `Oculars-static` and `testCCDBinning` with Qt 6.11.2 and GCC 15.3.0. CTest passed (1/1); direct QtTest execution passed (3 cases including setup and cleanup).
