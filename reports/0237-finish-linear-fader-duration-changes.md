# Finish linear fader transitions when duration changes

Severity: Low

`LinearFader::setDuration()` could shorten an active transition below its elapsed time. The fader then reported that it was no longer transitioning while retaining an intermediate `interstate`; consumers that use that value could remain partially visible indefinitely. A zero duration also left the displayed value unchanged when the boolean state changed.

The setter now completes the transition when its elapsed time reaches the new duration, applies zero-duration changes immediately, and ignores negative millisecond durations.

Validation: `stelMain` built with Qt 6.11.2 / GCC 15.3.0. `testStelFader` passed all 6 QtTest entries, covering zero-duration changes, shortening a running transition, and ignoring negative durations.
