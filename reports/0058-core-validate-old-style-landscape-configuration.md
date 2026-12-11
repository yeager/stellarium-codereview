# Validate old-style landscape configuration

## Defects

The old-style landscape loader indexes all five fields of each `sideN` texture definition without validating the field count or numeric values. It also uses the parsed texture number without checking it against `nbsidetex`. Invalid custom landscape data can therefore trigger an out-of-range access.

The loader also divides by `nbside * nb_decor_repeat` and stores the resulting fan-disk count in an unsigned 16-bit value. Zero counts divide by zero; large products can overflow that count.

Finally, optional light textures are stored after the side textures at offset `nbsidetex`, but the side loader and precomputation use `nbside` as that offset. The wrong offset selects the wrong light texture when the two counts differ and can index outside the allocated texture array.

## Change

Reject zero or oversized side/repeat products. Validate each side definition and texture index before accessing its fields or texture arrays. Use the allocated light-texture offset, `nbsidetex`, consistently.

## Verification

- `testLandscapeOldStyle` covers missing fields, invalid texture indices, non-numeric coordinates, valid side definitions, and zero/oversized side-repeat counts.
- `cmake --build /tmp/stellarium-review-build --target testLandscapeOldStyle -j4` passed.
- `QT_QPA_PLATFORM=offscreen /tmp/stellarium-review-build/src/testLandscapeOldStyle` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` passed all 44 test executables.
- A local check confirmed that all four bundled old-style landscape configurations meet the new count and side-definition validation.
