# 0482: Reject circular Solar System parents

Severity: Low

Solar System loading followed each body's parent chain to compute dependency order without cycle detection. A self-parent or circular hierarchy in a custom `ssystem.ini` caused the loader to loop indefinitely and prevented the Solar System from loading.

Track visited body names while computing parent depth. Skip entries whose hierarchy is cyclic and log a warning; unaffected bodies continue through the existing load path.

Validation: `stelMain` built successfully. `testSolarSystemParentOrder` passed 5/5 QtTest cases for acyclic order, self-parent, and multi-body cycles.
