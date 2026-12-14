# Retarget ScreenImage scale animations smoothly

**Severity: Low**

## Defect

When a running ScreenImage scale animation receives a new target, the code stops the timeline but starts the replacement at the previous target scale. At the midpoint of a 1-to-3 animation, retargeting to 4 therefore jumps from the displayed scale 2 to 3 before continuing.

## Fix

Use the graphics item's current animated transform as the next animation's starting scale.

## Validation

- Build target testScreenImageScale and stelMain — passed.
- Focused test testScreenImageScale — 3 passed, 0 failed.
- The regression test advances a Qt graphics animation to its midpoint, changes its target, and checks that the scale remains continuous.
