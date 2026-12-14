# Reject mismatched TLE satellite IDs

**Severity: Medium**

## Defect

The TLE catalogue parser took the satellite ID from line 2 without checking the ID on line 1. A mismatched pair was accepted and stored under line 2's ID, associating line 1's epoch data with another satellite's orbital elements.

## Fix

Decode and compare the IDs from both lines before accepting the TLE pair. Reject pairs with an invalid or mismatched ID.

## Validation

Built `testSatellites` and ran `testMismatchedTleIdsRejected`. The parser rejected a line 1 for NORAD 25544 paired with line 2 for NORAD 00005.
