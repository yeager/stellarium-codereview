# Apply the HiPS tile-width default

## Defect

HiPS defines `hips_tile_width` as a positive integer with a default of 512 pixels when omitted. `HipsSurvey::draw()` read the property without a fallback, producing zero for an omitted value, then divided by it while selecting the visible tile order. `getTile()` already used 512 as its fallback.

## Change

Read the width with the standard default, accept only positive integer values, and skip rendering when an explicitly supplied value is invalid. The same parsed width now controls render-order selection and tile splitting.

## Verification

- The focused test covers the missing-property default, string and numeric positive widths, zero, negative, fractional, and non-numeric values.
- Built the full `buildTests` target with Qt 6.11.2 and GCC 15.3.0.
- The focused test passes; all 52 CTest tests pass.

Reference: [IVOA HiPS 1.0 property table](https://www.ivoa.net/documents/HiPS/20160623/WD-HiPS-1.0-20160623.pdf#page=19) specifies a positive integer and default 512 for `hips_tile_width`.

No screenshot is needed for this metadata fallback.
