# Reject malformed DMS location input

## Finding

The free-form location parser converted degree-minute-second coordinates with an unanchored regular expression. It accepted a valid prefix while silently ignoring trailing text; for example, `12°junk` was parsed as 12 degrees. The resulting location could be treated as valid despite the malformed coordinate.

## Fix

Move angle parsing into a small internal helper and anchor the DMS expression to the full input. Decimal degrees and complete DMS values remain accepted.

## Validation

Built and ran `testLocationDistance`: 10 passed, 0 failed. The regression accepts `12°30'` and rejects `12°junk`.
