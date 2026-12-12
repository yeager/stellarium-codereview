# Validate Astrometry WCS responses

## Finding

`PlateSolver::parseWcsText()` set `WcsResult::valid` to true after scanning any response, including empty and incomplete data. Fields without matching cards remained uninitialized, yet `NebulaTexturesDialog::applyWcsSolution()` copied them into the interface and used them to calculate the image center. Duplicate cards were silently overwritten, and image dimensions were parsed as `double` then implicitly converted to `int`.

## Change

Initialize the result to zeroed values. Parse complete 80-character FITS cards, reject duplicate, missing, non-finite, invalid-coordinate, and invalid image-size fields, and set `valid` only after all ten required values pass validation. Add focused Qt tests for empty, incomplete, malformed, duplicate, and valid data.

## Validation

Built `NebulaTextures-static` and `testPlateSolver` with Qt 6.11.2. All three parser tests passed (5 QtTest cases including setup and cleanup). `git diff --check` passed. The pre-existing `testSkyCoords.cpp` is not registered as a CMake target in this checkout and was not run.
