# Scale pulsar proper motion in milliarcseconds

**Severity: Medium**

Pulsar `pmRA` and `pmDE` values are documented as milliarcseconds per year. The position calculation used `0.0001/3600` in its degree-to-radian expression; the milliarcsecond factor is `0.001/3600`. The implemented conversion was one tenth of the documented rate. A pulsar with 100 mas/year of declination motion therefore moved 1 arcsecond over 100 years instead of 10 arcseconds.

The conversion now uses Stellarium's `MAS2RAD` constant through a shared helper. The regression test checks the 100 mas/year, 100-year case against the expected 10-arcsecond angular offset.

Validation: built `Pulsars-static` and `testPulsarProperMotion` with Qt 6. CTest passed (1/1).
