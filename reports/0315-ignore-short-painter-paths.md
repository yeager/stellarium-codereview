# Ignore paths with fewer than two points

**Severity: Medium**

## Defect

`StelPainter::drawPath()` iterated with `i + 1 != points.size()`. For an empty vector, the condition was true at `i == 0`, and the function then indexed `points[0]` and `points[1]`. An empty trail can reach this method after `TrailGroup::reset()` clears its histories, causing an invalid read during drawing.

## Fix

Return before processing paths with fewer than two points. Such paths contain no segment to draw.

## Validation

Built the `stellarium` target successfully with Qt 6.11.2 and GCC 15.3.0. The first build attempt used the compiler's default temporary directory and hit a disk quota; the successful build set `TMPDIR` to `.build-tmp` in the source checkout. No focused runtime test was run because constructing `StelPainter` requires an active OpenGL context.
