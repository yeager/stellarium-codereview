# Link the VTS plugin's Qt dependencies

**Severity: Medium**

## Defect

The optional VTS plugin includes Stellarium core and script headers that require Qt OpenGL and QML. Its target did not link those Qt modules, so enabling `USE_PLUGIN_VTS` failed to compile `Vts.cpp` with missing `QOpenGLFunctions_1_0` and `QJSValue` headers.

## Reproduction

Configure with `USE_PLUGIN_VTS=ON` and build `Vts-static`. Before the fix, compilation stopped at the missing Qt OpenGL header; after adding OpenGL, it stopped at the missing Qt QML header.

## Fix

Link the VTS target against `Qt::OpenGL` and `Qt::Qml` to provide the required headers and libraries.

## Validation

- Configure with `USE_PLUGIN_VTS=ON` — passed.
- Build `Vts-static` — passed after adding both Qt dependencies.
