# Reject zero directions in the Mollweide projection

**Severity: Low**

The Mollweide forward transform divides the input latitude by its vector length. A zero direction therefore produces non-finite intermediate coordinates, while the CPU transform reports success. The shader performs the same division.

The CPU transform now rejects zero and non-finite vector lengths and writes finite clipped coordinates. The shader returns matching clipped coordinates for a zero vector. A regression test checks rejection and finite output.

Validation:

- `cmake --build . --target testStelProjector -j2` — passed.
- `QT_QPA_PLATFORM=offscreen ./testStelProjector testStelProjectorMollweide` — passed.
- `QT_QPA_PLATFORM=offscreen ./testStelProjector` — 14 passed, 0 failed.
