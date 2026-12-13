# Validate preset sky time before timezone conversion

**Severity: Low**

When `navigation/preset_sky_time` contains `nan`, `QString::toDouble()` accepts it. Preset startup then passes the non-finite value to `getUTCOffset()` before `setJD()` can apply its supported-range check. The date conversion performs floating-point to integer conversions on that value, which is undefined behavior.

Preset times are now checked against the supported Julian Day range before timezone conversion. Invalid saved values fall back to the current system JD, and the setter ignores invalid values instead of saving them.

Validation: `testJulianDayValidation` built successfully. Its focused fallback test passed, and CTest passed (1/1). A full application startup with a modified settings file was not exercised.
