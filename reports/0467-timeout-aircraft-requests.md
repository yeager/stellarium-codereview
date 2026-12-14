# 0467: Time out stalled aircraft requests

Severity: Low

The Planes plugin keeps one network reply in `inFlightReply`. If the aircraft provider accepts a request but never finishes it, later refreshes only set `pendingRefresh`; no new request can start until the reply finishes.

Abort aircraft requests after 30 seconds. The finished reply then follows the existing error path, clears the in-flight slot, and schedules a pending refresh when needed.

Validation: `Planes-static` built successfully. `testAircraftReplyTimeout` passed 3/3 QtTest cases, including aborting a reply that never completes.
