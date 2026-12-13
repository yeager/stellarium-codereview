# 0440 — Finish failed Help update checks

**Severity: Medium**

When the release API returns nonempty invalid JSON, parsing throws after the network manager's finished signal has been disconnected. The error handler set the message but left the reply allocated, kept the update state at Updating, and emitted no completion signal. The update button then refused later checks for the rest of the session.

The parse-error path now schedules reply deletion, clears the active reply, sets DownloadError, and emits checkUpdatesComplete().

## Validation

- HelpDialog.cpp compiled with the configured CMake build rules.
- The existing testStelJsonParser test passed (1/1), including its invalid-JSON exception case.
- The patch applies to the series state through patch 0439.
