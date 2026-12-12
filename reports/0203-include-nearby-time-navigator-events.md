# Include nearby events in Time Navigator searches

**Severity: Medium**

## Finding

`findNext()` began scanning one minute after the current time, and `findPrev()` stopped one minute before it. An event within that minute was excluded, so the search could return a much later occurrence instead of the nearest one.

## Change

Move the exclusive search boundaries to the adjacent representable Julian day using `std::nextafter`. This excludes an event exactly at the current time while keeping events immediately before or after it searchable. Add a regression test with events 30 seconds from the current time.

## Verification

- Before the fix, the regression test failed because a 30-second future event was below the search start.
- Built `TimeNavigator-static` and `testTimeNavigatorExtremum` with Qt 6.11.2 and GCC 15.3.0.
- All eight `testTimeNavigatorExtremum` cases passed after the fix.
