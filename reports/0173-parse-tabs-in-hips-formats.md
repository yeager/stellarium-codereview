# Parse tabs in HiPS format lists

## Finding

`hips_tile_format` is a blank-separated list. The parser split only on literal spaces, so a valid tab-separated value such as `fits<TAB>jpeg` was treated as one unsupported format. The selected tile extension was empty, preventing image tiles from loading. The IVOA HiPS specification defines this property as a blank-separated format list ([HiPS 2.0](https://ivoa.net/documents/HiPS/20260501/WD-HiPS-2.0-20260501.html)).

## Change

Normalize whitespace before splitting the format list. Preserve the existing preference for the first supported image format. Add tests for tabs, repeated spaces and unsupported formats.

## Verification

- Built `stelMain` and `testHipsTileFormat` with Qt 6.11.2 and GCC 15.3.0.
- `testHipsTileFormat`: 5 QtTest cases passed, including setup and cleanup.
- `git diff --check` passed.
