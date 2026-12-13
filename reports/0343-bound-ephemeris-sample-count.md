# Bound AstroCalc ephemeris sample counts

**Severity: Medium**

AstroCalc accepts a duration up to 1000 years and a custom step as small as 0.000001 minutes. `generateEphemeris()` converted `(endJD - startJD) / step` directly to `int`, then used the result to reserve the ephemeris list. Large valid UI inputs exceed the `int` range; zero or non-finite custom steps from configuration also made the conversion invalid.

Validate the range and step before conversion, and cap the total generated samples across selected objects at 100,000. Rejected requests leave the list empty and show a message asking the user to reduce the range or increase the step. The regression test covers the exact sample cap, out-of-range requests, invalid values, and the 1000-year/minimum-step case.

## Validation

- `testEphemerisSampleCount`: passed.
- `stellarium`, `stelMain`, and the focused test target built successfully.
- `git diff --check`: passed.
