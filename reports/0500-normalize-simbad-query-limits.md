# Normalize SIMBAD query limits

**Severity: Low**

## Defect

`SearchDialog` loaded SIMBAD result counts and search radii from configuration without applying the ranges used by the settings controls. Qt displayed a clamped spin-box value while signal blocking left the original value in the dialog. Coordinate lookups then sent that invalid value to SIMBAD, such as `set limit 0`.

## Fix

Normalize result counts to 1–10 and search radii to 1–150 arcseconds in the dialog setters. Store and emit the normalized values so configuration, UI, and requests agree.

## Validation

- Build `stelMain` — passed.
- Build `testSimbadResponse` — passed.
- `testSimbadResponse` — 6 test cases passed, including lower-bound, in-range, and upper-bound normalization for both settings.
