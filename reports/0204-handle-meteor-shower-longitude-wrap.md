# Handle meteor shower activity across solar longitude zero

**Severity: Medium**

## Finding

Meteor shower activity and peak offsets used ordinary range comparisons and subtraction on solar longitude. A season crossing 360° to 0° was therefore inactive after the rollover, and its peak distance could be almost 360° instead of a few degrees. The current catalog includes generic GNO activity from 335° through 8°, peaking at 354°.

## Change

Treat wrapped activity intervals as two ranges and compute peak offsets with the shortest signed angular difference. Use the same calculations for activity status, radiant drift, ZHR, and displayed rates. Add tests for wrapped and ordinary intervals.

## Verification

- Before the fix, the regression for 359° relative to a 1° peak failed with a difference of 358° rather than -2°.
- Built `MeteorShowers-static` and `testMeteorShowers` with Qt 6.11.2 and GCC 15.3.0.
- All four `testMeteorShowers` cases passed after the fix.
