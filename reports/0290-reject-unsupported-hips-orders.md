# Reject unsupported HiPS orders

**Severity: Medium**

HiPS metadata may declare `hips_order=14` or higher. Stellarium stores tile indices and intermediate pixel counts as signed `int`; a full sky at order 14 contains 3,221,225,472 tiles, which exceeds `INT_MAX`. The renderer could therefore overflow while traversing or calculating tiles. In addition, the Allsky tile-size calculation multiplies the per-face pixel count by 12 in `int`.

The renderer now validates `hips_order` and `hips_order_min` before loading the Allsky image or traversing tiles. It accepts integral orders from 0 through 13 and rejects malformed, fractional, negative, or higher values. Order 13 has 805,306,368 full-sky tiles and remains representable by the current pixel-index type.

The regression test covers the supported boundary, the first unsupported order, malformed values, and the default minimum order.

## Validation

- `testHipsOrder`: 5 passed, 0 failed.
- Built `stelMain`, `stellarium`, and `testHipsOrder`.
- Confirmed the corresponding order-14 signed multiplication overflow with UBSan.
