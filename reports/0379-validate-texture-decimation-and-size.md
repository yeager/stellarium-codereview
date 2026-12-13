# Validate texture decimation and output dimensions

**Severity: Medium**

The `astro/nebula_texture_decimation` setting was converted to an integer without validation. A value of zero—or nonnumeric text converted to zero—reached integer division in the asynchronous texture decoder. Large positive factors could also reduce an image dimension to zero. Separately, oversized images were capped independently by width and height, so non-square textures could be stretched to the wrong aspect ratio.

Use a positive decimation value at the configuration and texture-parameter boundaries. Calculate a nonzero output size and preserve the source aspect ratio when scaling to the OpenGL texture limit.

## Validation

- `testTextureDimensions`: passed for normal, zero, negative, and oversized decimation values and for aspect-preserving maximum-size scaling.
- `stelMain` built successfully.
- `git diff --check`: passed.
