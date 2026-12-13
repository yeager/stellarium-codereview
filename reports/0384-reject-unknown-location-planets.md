# Reject unknown planet names in location updates

**Severity: Low**

`/location/setlocationfields` ignored an unknown nonempty `planet` value and still returned `ok`. The client could report a successful location change while Stellarium retained the previous planet. Valid aliases are resolved to the planet's English name before storing the location.

Resolve the requested name and return HTTP 400 when no planet matches. Document the error response.

## Validation

- `testLocationPlanetResolution`: passed for a valid alias and an unknown name; failed resolution leaves the output unchanged.
- `testRemoteControl`: passed.
- `LocationService.cpp` built successfully.
- `git diff --check`: passed.

The available test covers the shared resolution helper; it does not initialize the full Solar System service.
