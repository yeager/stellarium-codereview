# Skip degenerate OBJ faces

**Severity: Medium**

## Defect

`StelOBJ` aborted the entire model load when it encountered a zero-area face. The bundled Sterngarten model contains two such faces, so the complete scene failed to load despite containing more than 71,000 other renderable faces.

## Fix

Skip zero-area triangles and polygons while continuing to parse the model. A file with no remaining faces is still rejected by the existing final validation.

## Validation

Before the fix, loading `Sterngarten_Wien_innerArea.obj` failed at line 60,685 on a collinear triangle. After the fix, the regular, optimized, and ground Sterngarten OBJ files all loaded; the regular and optimized models each produced 71,671 faces. Added a regression containing the same degenerate coordinates followed by a valid face. Built `stelMain` and `testStelOBJ`; all 33 test entries passed.
