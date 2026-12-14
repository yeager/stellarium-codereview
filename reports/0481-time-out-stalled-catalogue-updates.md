# 0481: Time out stalled catalogue updates

Severity: Low

The Meteor Showers, Nova, Pulsar, Quasar, and Supernova catalogue downloads had no timeout. A server that accepted a request but never responded left each update in `Updating` and its progress indicator active indefinitely. Exoplanets had the same failure mode, fixed in patch 0480.

Use a shared reply timeout for all six catalogue downloaders. After 30 seconds the reply is aborted and each existing completion handler reports the error and resets its update state.

Validation: `Exoplanets-static`, `MeteorShowers-static`, `Novae-static`, `Pulsars-static`, `Quasars-static`, and `Supernovae-static` built successfully. `testExoplanetRequestTimeout` passed 3/3 QtTest cases with a local server that accepts but does not answer a request.
