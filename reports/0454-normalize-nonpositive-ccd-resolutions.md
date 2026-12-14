# Normalize nonpositive Oculars CCD resolutions

**Severity: Medium**

Oculars accepts zero or negative CCD pixel resolutions from saved settings and object properties. The angular-resolution and crop calculations divide by these values, producing non-finite or incorrect overlay geometry.

CCD resolution setters and object-property construction now replace nonpositive values with the existing default of 4096 pixels. Positive values are preserved.

## Validation

- Built the Oculars static library with Qt 6.11.2.
- Built and ran `testCCDResolution`: PASS, 3 QtTest cases covering nonpositive, boundary, and positive values.
