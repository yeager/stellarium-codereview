# Select the shadow split from scene extents

**Severity: Medium**

When `shadowSplitWeight` is automatic, `S3DScene` selected a threshold using the maximum X and Y coordinates in the model bounds. These coordinates depend on the model origin, so translating unchanged geometry could select a different cascade split. Bounds entirely below zero were treated as a small scene because their maximum coordinate was negative.

The automatic choice now uses the larger of the model's X and Y extents (`max - min`). The existing thresholds remain unchanged. Regression tests verify that equal-sized bounds at different positive and negative offsets select the same split weight, including a large all-negative scene.

Validation: built `Scenery3d-static` and `testSceneShadowSplitWeight` with Qt 6.11.2 and GCC 15.3.0. CTest passed (1/1); direct QtTest execution passed (6 cases including setup and cleanup).
