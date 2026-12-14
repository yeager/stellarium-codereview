# 0476: Validate custom Delta-T inputs

Severity: Low

The custom Delta-T equation accepted non-finite coefficients and scalar parameters from configuration or setters. With the Custom algorithm selected, these values could produce a non-finite Delta-T and Julian ephemeris date, disrupting time-dependent calculations.

Initialize the equation coefficients to the documented defaults, ignore non-finite setter values, and replace any remaining non-finite Delta-T result with zero before returning it.

Validation: `stelMain` built successfully. `testCustomDeltaTSettings` passed 5/5 QtTest cases covering finite values, NaN and infinity scalars, and invalid coefficients.
