# Delete completed HiPS source replies

**Severity: Low**

`HipsMgr::loadSources()` kept each completed source-list reply as a child of the shared network manager until application shutdown. The manager loads its configured sources once, so the retained reply count is bounded by the number of sources, but the reply buffers and objects remain allocated after parsing.

The completion handler now schedules each reply for deletion after reading its response. The cleanup helper has a deferred-deletion test using a fake reply.

Validation: `stelMain` and `testNetworkReplyCleanup` built successfully. The focused CTest passed (1/1). The test confirms that a completed reply is deleted after deferred-delete events are processed.
