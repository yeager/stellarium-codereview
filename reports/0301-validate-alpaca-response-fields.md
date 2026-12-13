# Validate Alpaca response fields

**Severity: Medium**

`AlpacaDevice::handleReply()` used `QJsonValue::toInt()` to read `ErrorNumber`. Qt returns the default value, zero, when the field is missing or not an integer. The client therefore treated malformed responses as successful Alpaca replies and passed an absent `Value` to device callbacks. For example, an invalid `connected` response could be interpreted as `false`, causing the client to send a `Connected=True` command.

The client now rejects response objects unless `ClientTransactionID` and `ServerTransactionID` are unsigned 32-bit integers, `ErrorNumber` is a signed 32-bit integer, and `ErrorMessage` is a string. This matches the required fields in the [ASCOM Alpaca API response format](https://ascom-standards.org/AlpacaDeveloper/ASCOMAlpacaAPIReference.html).

## Validation

- Reproduced Qt's default-zero conversion for missing, string and fractional `ErrorNumber` fields.
- Added regression checks for missing and incorrectly typed response fields.
- Built `testTelescopeControl_Alpaca` and `stellarium`.
- Focused validation test: 3 passed, 0 failed.
- Full Alpaca suite: 32 passed, 0 failed.
