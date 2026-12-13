# Validate linked HiPS order ranges

**Severity: Medium**

`HipsSurvey::draw()` validated the color survey's order metadata, but read linked normals and horizons survey orders with `QString::toInt()` through `getPropertyInt()`. A malformed `hips_order` became zero and could force the color survey to render only order 0. The linked survey's `getAllsky()` also used an unchecked `hips_order_min` to build an Allsky URL.

The code now validates each linked survey's supported order range before using its maximum to limit rendering. Invalid ranges do not reduce the color survey's order, trigger Allsky requests, or load linked tiles. Valid linked surveys still constrain the maximum order.

Validation: `stelMain` and `testHipsOrder` built with Qt 6.11.2 and GCC 15.3.0. The focused CTest passed (1/1), covering supported ranges and rejection of malformed or inverted ranges.
