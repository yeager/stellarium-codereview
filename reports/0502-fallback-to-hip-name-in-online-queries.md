# Use HIP designations for unnamed stars in Online Queries

**Severity: Low**

## Defect

In name mode, Online Queries used a star's common English name as the URL parameter. Stars without a common name produced an empty parameter, so Wikipedia and custom queries could open their base URL instead of a page for the selected star.

## Fix

Use the star's HIP designation when its common English name is empty. Keep the common name for stars that have one.

## Validation

- Build `OnlineQueries-static` — passed.
- Build `testAavsoSelection` — passed.
- `testAavsoSelection` — 5 test cases passed, including common-name and HIP-designation selection.
- Patch application check against the post-0501 baseline — passed.
