# 0437 — Reload the restored Meteor Showers catalog

**Severity: Medium**

When an existing Meteor Showers catalog is incompatible or cannot be read, `init()` restores the default JSON file but leaves the in-memory shower list unchanged. The plugin therefore has no default showers for the rest of that session. `restoreDefaultSettings()` has the same problem after replacing the catalog.

After a successful restore, both paths now call `loadCatalog()` so the live list matches the replacement file. A failed restore does not trigger a load attempt.

## Validation

- `MeteorShowers-static` built successfully.
- Building `testMeteorShowers` was blocked when its dependency `stelMain` rebuilt: the existing unrelated `SearchDialog.cpp` error reports that `StelJsonParser::writeAtomically` is undeclared.
- The existing `testMeteorShowers` executable passed (1/1); it was already present and could not be relinked in this build because of the `stelMain` error.
