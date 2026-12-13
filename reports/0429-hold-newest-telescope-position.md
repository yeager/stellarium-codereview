# Hold the newest telescope position for future query times

**Severity: Medium**

`InterpolatedPosition::get()` scanned backward through its ring buffer when `now` was newer than the latest sample. The search stopped at the oldest sample and returned that position, causing telescope markers to jump backward. Telescope drivers query at `getNow() - time_delay`; RTS2 defaults to a 50 microsecond delay, so query times can routinely exceed the timestamp of the most recently received sample.

The method now returns the newest sample whenever the requested time is at or after its timestamp. A regression test covers this case and confirms that interpolation between samples still works.

Validation: `testInterpolatedPosition` built with Qt 6.11.2 and passed in CTest (2 cases).
