# Clear Scenery3d loading state after failure

**Severity: Medium**

When a Scenery3d scene failed to load, `loadSceneCompleted()` showed an error and returned without clearing `currentLoadScene` or emitting an empty `loadingSceneIDChanged` value. A retry for the same scene was rejected as already loading, and observers retained a stale loading state.

The failure path now clears the pending scene and emits the empty loading ID before returning.

## Validation

- Built `Scenery3d-static` with Qt 6.11.2.
- Built and ran `testSceneLoadState`: PASS, 3 QtTest cases.
- The test covers reset of the pending scene state. The Scenery3d plugin compiled; the test does not run the asynchronous scene-loading workflow.
