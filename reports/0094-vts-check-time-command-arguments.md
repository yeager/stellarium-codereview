# Check VTS time-command arguments before access

## Defect

The VTS protocol handler read `token[1]` for a `TIME` command before checking the token count. A bare `TIME` message therefore accessed an element outside the token list.

## Change

Check for the required argument before inspecting the second token. The check is isolated in a small helper so the single-token case can be tested independently of the optional VTS plugin.

## Verification

- `testVtsProtocol` covers a bare `TIME` token, a numeric argument, and `TimeModeChanged`; all 3 QtTest cases pass.
- The full `buildTests` target builds, and all 61 CTest tests pass.
- The optional `Vts-static` target could not be compiled because this environment lacks `QOpenGLFunctions_1_0` from `libqt6opengl6-dev`.

No screenshot is needed; the defect is an unchecked token index.
