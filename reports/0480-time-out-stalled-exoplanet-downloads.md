# 0480: Time out stalled exoplanet downloads

Severity: Low

The exoplanet catalogue download had no timeout. A server that accepted the request but stopped responding could leave the update state at `Updating` indefinitely and keep the progress indicator active.

Abort the reply after 30 seconds. The existing completion handler then reports the network error and resets the update state.

Validation: `Exoplanets-static` built successfully. `testExoplanetRequestTimeout` passed 3/3 QtTest cases, including a local HTTP server that accepts but does not answer the request.
