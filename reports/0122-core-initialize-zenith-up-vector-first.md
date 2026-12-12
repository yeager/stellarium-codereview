# Initialize the zenith up vector before the view direction

## Finding

`StelMovementMgr::resetInitViewPos()` handles an initial view at the zenith (`init_view_pos` with a third component of at least 1). It set the zenith direction before replacing the default up vector. At that point both vectors pointed at the zenith. `StelCore::lookAtJ2000()` normalizes their zero cross product, leaving a non-finite view transform; a later projection construction asserts in debug builds.

## Reproduction

1. Build with assertions enabled for the Stellarium core target.
2. Set `[navigation] init_view_pos=0,0,1` and disable the atmosphere.
3. Enable the main view debug logging category so startup dumps module action priorities.
4. Start Stellarium.

Before the fix, startup aborts at `StelProjector.cpp:36` with `ASSERT: "transfoMat[0]==transfoMat[0]"` while dumping the `ActionDraw` priorities. This was reproduced under Xvfb with Qt 6.11.2.

## Fix

Choose and normalize the horizontal up vector first, then set the zenith view direction. `lookAtJ2000()` therefore receives non-parallel vectors.

## Validation

- Built the `stellarium` target with core assertions enabled (Qt 6.11.2).
- Reproduced the assertion before the change with the configuration above.
- Repeated the same startup after the change; all module priority dumps completed and the process remained running until the test timeout.
