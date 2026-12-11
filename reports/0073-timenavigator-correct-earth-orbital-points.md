# Correct Earth perihelion and aphelion estimates

## Defect

`earthOrbitalPoints()` used the Sun's mean anomaly in correction terms attributed to Meeus table 27.a. The table defines five perturbation arguments as functions of the event index `k`. The implementation also used the wrong sign for the leading perihelion term and omitted the remaining terms. This shifted event estimates by several hours in checked examples.

## Change

Compute all five Meeus correction terms from the integer perihelion or half-integer aphelion index. Keep the existing first approximation and convert the result from JDE to JD as before.

## Verification

- Added perihelion and aphelion regression cases based on the 2003 and 2000 examples documented by PyMeeus. Both regression cases failed with the prior correction formula and pass with this change.
- Built `TimeNavigator-static` and `testTimeNavigatorExtremum` with Qt 6.11.2 and GCC 15.3.0.
- Full CTest suite: 48/48 passed.
- Meeus's approximation is not an ephemeris comparison; the tests allow up to 0.3 day and 0.25 day from the published example times.

Reference: [PyMeeus Earth perihelion/aphelion implementation](https://pymeeus.readthedocs.io/en/latest/_modules/pymeeus/Earth.html).
