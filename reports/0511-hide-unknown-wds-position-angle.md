# Hide unknown WDS position angles

**Severity: Low**

## Defect

The WDS catalog uses `-1` for an unknown position angle. Star info, narration, and the object info map treated that sentinel as a measured angle. The bundled catalog has 540 such records among 22,993 rows; HIP 1022 is one example.

## Fix

Show or export a WDS position angle only when it is finite and in the range [0, 360). Preserve position angles calculated from a binary orbit and retain other WDS data when the catalog angle is unknown.

## Validation

- Build `stelMain` — passed.
- Build `testStarCatalogRecords` — passed.
- `testStarCatalogRecords` — passed, including checks for the `-1` sentinel and valid boundary values.
