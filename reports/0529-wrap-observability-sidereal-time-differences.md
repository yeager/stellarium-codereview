# Wrap Observability sidereal-time differences

**Severity: Low**

## Defect

Observability compared sidereal times by direct subtraction after normalizing each value to `[0, 24)`. Events close across midnight were therefore treated as nearly 24 hours apart. For example, 0.02 h and 23.98 h differ by 0.04 h, but the code measured -23.96 h and discarded the event against its five-minute tolerance. This affected heliacal, acronychal, and cosmical rise and set dates.

## Fix

Calculate each difference as the signed shortest distance on a 24-hour cycle.

## Validation

- Build `Observability-static` — passed.
- `testObservabilityEventDay` — passed, including wraparound cases in both directions and ordinary differences.
