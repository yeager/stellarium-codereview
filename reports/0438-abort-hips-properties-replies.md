# 0438 — Abort HiPS properties requests when surveys are destroyed

**Severity: Medium**

Each `HipsSurvey` starts an asynchronous request for its `properties` file. The reply was held only in the completion lambda, so destroying a survey disconnected the callback but left the request active. A stalled request could retain a reply and network resources after the survey had been removed; repeated survey reloads could accumulate these requests.

The survey now stores its properties reply, clears the pointer when the request completes, and disconnects, aborts, and schedules deletion of any outstanding reply in its destructor. The existing allsky reply remains separate.

## Validation

- The changed `StelHips.cpp` object compiled with the configured CMake build rules.
- `testNetworkReplyCleanup` compiled against Qt 6.11.2 and passed 7/7 cases.
- `git diff --check` passed.
- The patch applies to the series state after patch 0437.
