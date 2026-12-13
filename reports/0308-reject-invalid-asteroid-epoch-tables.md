# Reject invalid asteroid epoch tables

**Severity: Low**

## Defect

The optional asteroid ephemeris loader converted missing or malformed JSON fields to `0.0` and installed those values as orbital elements. A single bad epoch could therefore replace an asteroid's working orbit with invalid parameters, producing incorrect positions.

## Fix

Validate that each epoch has all required numeric fields, finite values, increasing dates, positive perihelion distance and mean motion, and elliptic eccentricity. Reject the entire epoch table for that asteroid on failure so its standard orbit remains active.

## Validation

Built `stellarium` and `testAsteroidElementsParser`. The focused test passed, covering valid data, missing fields, duplicate epochs, zero mean motion, and non-finite dates. Checked all four bundled asteroid tables against the same constraints; none were rejected.
