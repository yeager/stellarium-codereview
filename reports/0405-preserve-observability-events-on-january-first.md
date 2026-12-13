# Preserve Observability events on January 1

**Severity: Low**

Observability stores event dates as zero-based day indexes, with index 0 representing January 1. Its yearly event calculations used `day > 0` to classify a qualifying event, so an event occurring only on January 1 was reported as absent. The cosmical rise and set formatter also treated index 0 as “None.” Multiplying an invalid day index by -1 could not distinguish an invalid event on day 0 from a valid one.

The calculations now retain the day index only when its time difference is within the existing 0.083-hour tolerance; otherwise they use the -1 sentinel. Event classification and date formatting accept index 0.

Regression coverage: `testObservabilityEventDay` checks a qualifying event on index 0, later event dates, missing dates, and the tolerance boundary.

Validation: `Observability-static` and `testObservabilityEventDay` built with Qt 6.11.2 and GCC 15.3.0. CTest passed (1/1).
