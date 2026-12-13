# Validate the Scenery3d shadow split weight

**Severity: Medium**

Scenery3d documents `shadowSplitWeight` as a value from 0 to 1, but loaded the value without checking the range. `S3DScene::init()` only replaces negative weights, so values above 1 and non-finite values reached the cascade split calculation.

For near/far planes 0.1 and 1000, weight 2, and a 0.25 split, the renderer's blend formula produces a near plane of -248.075. This can invalidate the shadow frusta for the affected scene.

The loader now maps non-finite and out-of-range values to the existing negative sentinel. `S3DScene::init()` then applies its existing scene-size heuristic. Values in the documented range remain unchanged.

Regression coverage: `testSceneShadowSplitWeight` checks both endpoints, negative and above-range values, NaN, and infinity.

Validation: `Scenery3d-static` and `testSceneShadowSplitWeight` built with Qt 6.11.2 and GCC 15.3.0. CTest passed (1/1).
