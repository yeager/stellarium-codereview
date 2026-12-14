# Refresh planet HiPS attachments

**Severity: Low**

## Defect

Changing or clearing a planet's normal or horizon HiPS survey left stale layer pointers or textures in the color survey. Cached tiles retained their previous layer textures, and `Planet::setSurvey()` did not forward null attachments.

## Fix

Forward normal and horizon survey pointers on every `Planet::setSurvey()` call. When an attachment pointer changes, clear the color survey's tile registry and cache so tiles load the current textures.

## Validation

- Build `stelMain` — passed.
- Build `testHipsSurveyAttachment` — passed.
- `testHipsSurveyAttachment` — 4 test cases passed, covering cache invalidation on replacement/removal and forwarding null optional layers.
- Patch application check against the post-0503 baseline — passed.
