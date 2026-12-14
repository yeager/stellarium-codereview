# Constrain NebulaTextures image deletion

**Severity: Low**

## Defect

NebulaTextures builds image paths by concatenating `imageUrl` from its JSON configuration with the plugin data directory. Restore Defaults and Remove Texture then delete that path. A value such as `../../Documents/important.txt` can therefore cause either action to delete a file outside the plugin directory.

## Fix

Resolve deletable images only when `imageUrl` is a single local filename. Apply the same check in both deletion paths.

## Validation

- `cmake --build stellarium-build-review --target testNebulaTextureImagePath NebulaTextures-static -j2` — passed.
- `QT_QPA_PLATFORM=offscreen stellarium-build-review/plugins/NebulaTextures/src/testNebulaTextureImagePath` — 4 passed, 0 failed.
- Regression cases cover ordinary filenames, parent traversal using both slash styles, absolute and drive-relative paths, and empty values.
