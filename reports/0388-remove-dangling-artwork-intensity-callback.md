# Remove the dangling artwork intensity callback

**Severity: High**

`ScmSCLoader::parseIndexJsonArtwork()` creates a local `ScmConstellationArtwork`, calls `setupArt()`, and copies it into a `ScmConstellation`. The artwork constructor connects `ConstellationMgr::artIntensityChanged` to a lambda capturing the local object's `this` pointer. After the local object is destroyed, changing art intensity invokes the lambda through a dangling pointer.

The artwork no longer subscribes to the signal. It reads the current intensity from `ConstellationMgr` when drawing, preserving live updates without a callback tied to a copied value object.

Validation: the Sky Culture Maker plugin and `testScmSCLoader` built successfully; CTest passed (1/1). The GUI reproduction and an AddressSanitizer run were not available in this test configuration.
