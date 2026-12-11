# 0027 — Refresh Time Navigator controls after restoring defaults

[Patch](../patches/0027-time-navigator-refresh-controls-after-restoring-defaults.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

The Time Navigator settings dialog binds its checkboxes to module properties. `restoreDefaults()` reloads the three flags directly from the configuration file, so it sends no property change signals and does not update the toolbar button. After confirming Restore defaults, the module has the default values while the dialog still shows the old choices. Clicking an apparently unchecked box then writes the already restored `true` value, leaving it enabled.

Reproduction: start with Show button=false, Select object=false, Center view=true; open Settings and confirm Restore defaults. The original module reports true,true,false but the dialog still shows false,false,true. Clicking Show button and Select object leaves both flags true. The same clicks after this patch set both flags false, as the displayed default state indicates.

Call the existing setters after loading defaults. The setters update the toolbar button and emit the property change signals used by the dialog.

## Files

- [plugins/TimeNavigator/src/TimeNavigator.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/TimeNavigator/src/TimeNavigator.cpp)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
/usr/bin/python3 tests/runtime/time-navigator-restore.py
```

The helper starts a private Xvfb display, opens the real Settings tab, confirms Restore defaults, clicks two checkboxes, and reads the module flags through the scripting API. It fails on the original implementation and passes with this patch. It uses a 1024×768 English interface with fixed click coordinates.

Evidence:

- [Before: controls remain stale](../evidence/runtime-tests/before-time-navigator-restore.log)
- [After: controls follow restored values](../evidence/runtime-tests/after-time-navigator-restore.log)
- [Full test suite](../evidence/ctest.log)

The full build and all 35 test executables pass. All 27 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Limits

The GUI fixture uses X11 software rendering and fixed positions. The before/after Settings dialog frames were inspected locally; screenshots are not included because the test's property checks give a repeatable result. No hardware integration was tested.
