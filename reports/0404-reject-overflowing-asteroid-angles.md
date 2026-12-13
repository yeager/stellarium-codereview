# Reject overflowing asteroid angle conversions

**Severity: Medium**

The asteroid element parser checked that angular inputs were finite, then converted degrees with `value * M_PI / 180`. A large finite JSON value such as `1e308` overflowed during multiplication and became an infinite orbital angle. The parser accepted the epoch and passed the invalid value into orbit calculations.

The parser now checks every converted angle and mean motion for finiteness before appending the parsed epoch. Invalid input leaves the caller's result unchanged.

Regression coverage: `testAsteroidElementsParser::rejectsInvalidEpochsWithoutChangingResult` checks an inclination of `1e308` and confirms rejection without changing the existing result.

Validation: `testAsteroidElementsParser` built with Qt 6.11.2 and GCC 15.3.0; CTest passed (1/1).
