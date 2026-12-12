# Clamp the sporadic meteor rate

**Severity: Medium**

## Finding

The sporadic meteor-rate control is limited to 240,000 in the UI, but `SporadicMeteorMgr` accepted any signed integer through its constructor, Qt property, and saved configuration. At `INT_MAX`, the per-frame generator attempted thousands of meteor constructions at normal frame rates and substantially more after a long frame, making the application unresponsive.

## Fix

Clamp constructor and setter values to the supported interval `[0, 240000]`.

## Validation

A constructor regression failed before the fix: `getZHR()` returned `2147483647` instead of `240000`. The targeted test passes after the fix. Built `testSporadicMeteorRate`; it passed, including negative, normal, boundary, and oversized inputs. `git diff --check` passed.
