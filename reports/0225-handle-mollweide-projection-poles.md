# Handle poles in the Mollweide projection

Severity: Medium

The Mollweide forward projection used Newton-Raphson iterations to solve for its auxiliary latitude. At either geographic pole, the initial value is ±π/2 and the derivative is zero; the residual is also zero, so the first iteration evaluates 0/0 and turns the projected coordinates into NaN. The GLSL shader had the same failure.

The CPU and shader implementations now clamp the normalized sine of latitude to its valid range and use the exact ±π/2 solution at the poles, bypassing Newton-Raphson there.

The projector regression test now checks that both poles produce finite coordinates at the expected ellipse boundary. `testStelProjector` passes all 14 QtTest entries, and the modified projector source compiles under Qt 6.11.2 / GCC 15.3.0.
