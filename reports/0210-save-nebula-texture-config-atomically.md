# Save nebula texture configuration atomically

**Severity: Medium**

## Defect

NebulaTextures ignored configuration-save failures when adding or removing a custom texture. Removal deleted the image before saving the updated JSON, so a failed save left the old configuration pointing to a missing image. `TextureConfigManager::save` also wrote directly to the destination and did not check for a short write, which could leave a truncated configuration.

## Fix

Write JSON through `QSaveFile`, check the complete write, and commit atomically. Report save failures in the dialog. Remove an image only after the updated configuration is saved successfully.

## Validation

- `testTextureConfigManager` covers successful JSON persistence and an atomic-save failure when the destination directory cannot create a temporary file; the existing JSON remains intact.
- `NebulaTextures-static` builds successfully with Qt 6.11.2.
- `testTextureConfigManager` passes: 5 checks, 0 failures.
