# Schedule failed multi-level JSON tiles for cleanup

**Severity: Medium**

Empty responses and JSON or tile metadata parse failures marked a tile as failed but left its deletion timestamp unset. `getTilesToDraw()` then skips the failed tile, while `deleteUnusedSubTiles()` waits for every child to have a deletion timestamp before removing an expired subtree. A failed child could therefore block cleanup and remain unavailable for retry while its parent stayed loaded.

All terminal load failure paths now set the error state, clear the downloading state, and schedule deletion using the same transition.

Validation: `testNetworkReplyCleanup` built and passed (1/1), including a failure-state regression. `stelMain` built successfully with the changed production source. No GUI network integration test was run.
