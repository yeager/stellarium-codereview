# Reject unsupported meteor shower activity years

**Severity: Medium**

Meteor shower activity years were converted to `int` without a range check. When a matching activity uses `-2147483648`, `hasConfirmedShower()` passes it to `JDfromSolarLongitude()`. The calendar conversion evaluates `year - 1`, and the solar-longitude formula also subtracts 2000, causing signed overflow.

Activity years are now limited to the documented calculation range of −1000 through 5000. The catalog's `generic` year remains supported. Invalid records are rejected before they enter the activity list.

Regression coverage parses `-2147483648` from JSON, checks both supported boundaries, preserves generic and historical years, and rejects malformed or out-of-range values. Validation: built `MeteorShowers-static` and `testMeteorShowerYear` with Qt 6. CTest passed (1/1).
