# Handle invalid Telescope Control JSON

**Severity: Medium**

## Defect

Telescope Control parsed saved telescope definitions and device model files without catching JSON parser errors. Malformed user configuration could throw during plugin initialization and stop Stellarium from starting.

## Fix

Catch parse failures in both loaders. Invalid saved telescope definitions result in an empty in-memory configuration; an invalid device model file falls back to the embedded model list. Neither path overwrites the invalid user file.

## Validation

Built `stellarium` and `testTelescopeConfigurationValidation`. The focused test passed 9 test cases, including valid and malformed JSON parser inputs and existing telescope configuration checks.
