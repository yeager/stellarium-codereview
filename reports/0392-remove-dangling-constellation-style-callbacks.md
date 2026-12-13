# Remove dangling constellation style callbacks

**Severity: High**

Each `ScmConstellation` connected four `ConstellationMgr` signals to lambdas capturing `this`. Replacing the current Sky Culture Maker project destroys its constellations but leaves those contextless connections active. A later change to line thickness, label size, or color can call a lambda through a destroyed object.

The class no longer stores signal-driven style copies. It reads current style values from `ConstellationMgr` while drawing, so destroying a constellation leaves no callbacks behind.

Validation: the Sky Culture Maker plugin and `testScmSCLoader` built successfully; CTest passed (1/1). The GUI lifetime sequence and AddressSanitizer were not exercised in this configuration.
