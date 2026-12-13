# Clear chart data when reloading the exoplanet catalog

**Severity: Medium**

`Exoplanets::setEPMap()` rebuilds the catalog after an online update or manual reload. It cleared the six chart lists for planet properties, but left the nine host-star chart lists populated. New catalog values were appended to those lists, so chart modes 6–14 could include values from the previous catalog.

The chart lists are now stored in one `ExoplanetChartData` value and reset together before `setEPMap()` rebuilds them. The chart getter uses that same value, keeping all 15 modes tied to the current catalog.

A regression test seeds all 15 modes, resets the data as the catalog reload does, and checks that every mode is empty before replacement values are added.

Validation: built `Exoplanets-static` and `testExoplanetChartDataReset` with Qt 6.11.2 and GCC 15.3.0. CTest passed (1/1); direct QtTest execution passed (3 cases including setup and cleanup).
