# Load multiple OBJ material libraries

**Severity: Medium**

## Defect

The OBJ `mtllib` parser treated the entire remainder of the statement as one filename. Valid OBJ files that list multiple material libraries therefore loaded none of them, and a later `usemtl` reference caused the model load to fail.

## Fix

Load each whitespace-separated library when the full remainder is not an existing file. Preserve the existing single-file path behavior for filenames containing spaces.

## Validation

The regression with two MTL libraries failed before the fix. The new tests cover multiple libraries and a single library filename containing spaces. Built `stelMain` and `testStelOBJ`; all 32 test entries passed.
