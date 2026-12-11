# Reject invalid Nebula Textures centers

## Defect

When opening a saved custom texture, `calculateCenter` skipped malformed corner entries and returned a center from the remaining points. The dialog then moved the sky view to that incomplete center. A degenerate set of valid coordinates also returned `(0, 0)`, which the dialog treated as a valid destination.

## Change

Make center calculation report failure for malformed, non-numeric, non-finite, out-of-range declination, or degenerate corner sets. The dialog now leaves the current view unchanged when calculation fails.

## Verification

- Regression cases cover a valid quadrilateral crossing RA 0°, malformed corners, an invalid declination, and an antipodal degenerate set.
- Built the Nebula Textures plugin and `testSkyCoords` with Qt 6.11.2 and GCC 15.3.0.
- The focused test passes; all 51 CTest tests pass.

No screenshot is needed for this navigation guard.
