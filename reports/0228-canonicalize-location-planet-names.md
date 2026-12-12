# Canonicalize Remote Control location planet names

Severity: Medium

`setlocationfields` accepts planet aliases through `SolarSystem::searchByName()` but stored the submitted text in `StelLocation::planetName`. `StelCore::moveObserverTo()` constructs a `StelObserver` for this request, and `StelObserver` resolves that field with `searchByEnglishName()`. An accepted alias that is not an English name therefore fell back to Earth while the request reported success.

The handler now stores the resolved planet object's English name. The reproduction follows an alias accepted by `searchByName()` through the location update and into the observer's English-name lookup; the normalized value resolves to the same planet.

Validation: the Remote Control target and `testRemoteControl` built with Qt 6.11.2 / GCC 15.3.0. All 56 test entries passed. The existing suite does not initialize the Solar System or exercise this endpoint's planet change at runtime.
