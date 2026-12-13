# Guard return home against missing planets

**Severity: High**

`StelLocation::isValid()` checks the role and geographic coordinates, but does not confirm that `planetName` names a loaded Solar System object. `StelCore::returnToHome()` accepted such a location, then dereferenced the null result of `SolarSystem::searchByEnglishName()` while updating landscape flags. A saved home location with valid coordinates and a removed or misspelled planet could crash Stellarium when Return Home was invoked.

The method now checks both location validity and planet lookup before moving the observer or updating landscape state. It logs and returns when either check fails.

Regression coverage: `testReturnHomeTarget` confirms that a location with valid coordinates and an unresolved planet is rejected, along with an invalid location; a valid location with a resolved planet is accepted.

Validation: `stelMain` and `testReturnHomeTarget` built with Qt 6.11.2 and GCC 15.3.0. CTest passed (1/1).
