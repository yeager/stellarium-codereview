# Validate packed permanent minor-planet numbers

## Finding

`readMpcOneLineMinorPlanetElements()` decodes a permanent number by reading four base-62 characters after `~` without checking the trimmed field length. The input-line length guard does not validate this field, so a short designation such as `~` reaches out-of-range string access. A Qt debug-mode reproduction triggered an assertion.

## Change

The permanent-number decoder now requires the five-character `~` plus four-character form and rejects any invalid base-62 digit before computing the number. The MPC line parser returns no object for a malformed field.

## Validation

- `testSolarSystemEditor testPermanentMinorPlanetNumberDecoding`: passed for short, invalid, and valid designations.
- Full CTest suite: 41/41 passed.
- Before-fix Qt debug-mode reproduction of indexing position 1 in `~`: assertion failure, exit status 134.
