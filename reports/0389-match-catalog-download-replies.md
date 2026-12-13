# Match catalog download replies

**Severity: Medium**

Six catalog plugins and `HelpDialog` connect to the shared `QNetworkAccessManager::finished` signal. Their completion handlers accepted any reply, disconnected themselves, and processed it as the catalog or release response. An unrelated request could therefore end an update early and prevent the intended reply from being handled.

The handlers now ignore replies that do not match their active request. A focused test covers matching, unrelated, and null replies.

Validation: the six affected plugin libraries and `stelMain` built successfully. The focused reply identity test passed, and CTest passed (1/1). A live network race was not exercised.
