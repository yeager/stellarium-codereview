# Bound sky-culture partition counts

## Defect

`StelSkyCultureSkyPartition` converts JSON partition values to integers and uses their product to generate cultural grid lines. Zero values lead to division by zero, negative values make the generation loop run indefinitely, and very large products can allocate excessive lists. Empty partition arrays also leave consumers without a first partition count.

## Change

Reject non-finite, non-integral, non-positive, and out-of-range values. Reject sequences whose product exceeds 360,000 before generating any lines. Existing supported sequences, including `[27]`, remain valid.

## Verification

- The regression test rejects empty, zero, negative, oversized, and overflowing counts; it accepts current sky-culture sequences `[12, 30]`, `[27, 4]`, `[28, 3, 2]`, and `[27]`.
- Built the full `buildTests` target with Qt 6.11.2 and GCC 15.3.0.
- The focused test passes; all 50 CTest tests pass.

No screenshot is needed for this input-validation path.
