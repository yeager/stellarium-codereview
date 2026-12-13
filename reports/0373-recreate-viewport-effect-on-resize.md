# Recreate viewport effects after window resize

**Severity: Medium**

`StelApp::glWindowHasBeenResized()` tried to rebuild the active viewport effect by setting it to `none` and then restoring its name. `setViewportEffect()` returns immediately when asked to set the current effect. As a result, the `none` call did not remove the active effect, and restoring the same name did not rebuild it. The spherical-mirror mapping and its render buffer therefore kept the old viewport dimensions after resizing.

Only remove and restore the effect when one is active. This lets the existing `setViewportEffect()` logic delete the old GL resources and construct the mapping for the new viewport. The disabled-effect resize path no longer writes a redundant setting.

## Validation

- `stellarium` built successfully with the change.
- `git diff --check`: passed.
- The patch-series verifier checks ordered application.
- No automated GUI resize fixture is available for the spherical-mirror effect; runtime rendering after resize remains unverified.
