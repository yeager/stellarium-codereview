# Keep invalid telescope configurations open

**Severity: Medium**

## Finding

`TelescopeControl::addTelescopeAtSlot()` returns `false` when a configuration is invalid, including an RTS2 telescope with an empty URL. The configuration dialog ignored the result for every connection type except Alpaca, emitted `changesSaved`, and closed. The telescope list could then show a row that was never stored.

## Fix

Check the result for each connection type. On failure, show an error and keep the configuration dialog open. Emit `changesSaved` only after the manager accepts the configuration.

## Validation

Added a regression test confirming that an empty RTS2 URL is rejected and a configured URL is accepted. Built `TelescopeControl_gui` and `testTelescopeConfigurationValidation`; the focused test and complete test target passed.
