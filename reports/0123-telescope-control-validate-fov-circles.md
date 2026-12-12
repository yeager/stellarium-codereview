# Validate telescope field of view circles

## Finding

Telescope circle values are documented as degrees. Configuration loading converts each saved value with `QVariant::toDouble()` without checking conversion success or the result. Positive infinity and values greater than 360 degrees pass `TelescopeClient::addOcular()` and produce invalid or oversized drawing radii. Invalid text converts to zero and is retained by configuration loading, although the client later drops it.

## Fix

Accept only finite field of view values in `(0, 360]`. Filter saved values during configuration loading and enforce the same rule when adding a circle to a client.

## Validation

- The Qt regression covers valid bounds, zero, negative values, values above 360 degrees, NaN, infinity and invalid text.
- `testComputations testTelescopeOcularFovValidation` passes under Qt 6.11.2.
- `TelescopeControl-static` builds successfully.
