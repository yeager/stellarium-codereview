# Bound Solar System line thickness settings

**Severity: Medium**

The ephemeris, orbit, and trail line thickness properties are writable through Stellarium's property manager. Their UI spin boxes restrict values to 1–5 px, but the setters accepted other integers from scripts or configuration. During rendering, a scaled zero or negative value could reach `glLineWidth`, which requires a positive width; OpenGL rejects the call and leaves the intended width unapplied.

Clamp all three setters to the existing 1–5 UI range and store and emit the effective ephemeris value. The regression test covers out-of-range integers and valid boundary values.

## Validation

- `testSolarSystemLineThickness`: passed.
- `stelMain` and the focused test target built successfully.
- `git diff --check`: passed.
