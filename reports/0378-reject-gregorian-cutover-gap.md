# Reject dates in the Gregorian cutover gap

**Severity: Medium**

`CLIDate::parse()` accepted 1582-10-05 through 1582-10-14. `StelUtils::getJDFromDate()` interprets these dates using the Julian calendar, while conversion back to a displayed date applies the Gregorian calendar. For example, requesting 1582-10-10 can display as 1582-10-20.

Reject dates in the ten-day Gregorian reform gap. Keep the adjacent valid dates, October 4 and October 15, accepted.

## Validation

- `testCLIDate`: passed, including all ten rejected dates and both adjacent valid dates.
- `git diff --check`: passed.
