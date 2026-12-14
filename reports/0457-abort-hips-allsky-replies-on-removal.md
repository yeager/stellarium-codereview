# Abort HiPS allsky replies on survey removal

**Severity: Medium**

`HipsSurvey` owns the allsky download reply while it processes the request. Destroying a survey during an active transfer did not abort or schedule deletion of that reply. The network operation could continue after the survey was removed.

The destructor now aborts and schedules deletion of the allsky reply, using the existing cleanup helper.

## Validation

- Built `stelMain` with Qt 6.11.2.
- Built and ran `testNetworkReplyCleanup`: PASS, 3 QtTest cases.
- The unit test covers abort, signal disconnection, pointer clearing, and deferred deletion. The application code compiled; the test does not instantiate a full HiPS survey.
