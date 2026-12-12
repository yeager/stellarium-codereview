# Validate MPC orbital dates

## Finding

MPC comet records are matched with a pattern that accepts any two digit month and day. The parser converted these fields to a Julian date without checking the calendar date, so malformed dates such as month 13 or February 30 could produce an orbital epoch or perihelion time that Stellarium treats as valid.

## Fix

Reject invalid perihelion dates, including non-finite day values. Store a perturbed-solution epoch only when its year, month, and day form a valid calendar date; otherwise use the existing fallback to the perihelion time.

## Validation

- `testSolarSystemEditor testMpcPerihelionDateValidation` passes under Qt 6.11.2.
- `testSolarSystemEditor` builds successfully.
