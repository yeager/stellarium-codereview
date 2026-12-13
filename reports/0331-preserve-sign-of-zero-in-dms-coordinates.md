# Preserve the sign of zero in DMS coordinates

**Severity: Medium**

## Defect

The DMS parser determined direction by comparing the parsed degree value with zero. A coordinate such as `-0°30'` parses to negative zero, which compares equal to zero; its minutes were therefore added as positive. This placed locations on the wrong side of the equator or prime meridian, by up to one degree.

## Fix

Use the explicit sign in the degree token when applying minutes and seconds. `QString::toFloat()` may parse `-0` as positive zero, so inspecting the resulting float sign bit is insufficient.

## Validation

A Qt 6 harness reproduced `-0°30'` as `+0.5°` with the previous patch. After this correction, the harness returned `-0.5°` for `-0°30'` and `+0.5°` for `+0°30'`. `testLocationDistance` could not be rebuilt because the existing `SearchDialog.cpp` compilation error prevents rebuilding `stelMain`.
