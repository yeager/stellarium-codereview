# Reject meteor-shower records with no activity periods

## Finding

`MeteorShower` accepted a record when the `activity` key existed, even if its list was empty. Construction later accessed `m_activities.at(0)` while filling generic activity values. An empty list therefore caused an out-of-range access instead of rejecting the malformed catalog entry.

## Change

Reject an empty activity list before accessing the Solar System module or building the activity list. The object remains `INVALID`, which `MeteorShowers::loadMeteorShowers()` already skips.

## Validation

- `cmake --build /tmp/stellarium-review-build --target testMeteorShowers -j6` — passed.
- `QT_QPA_PLATFORM=offscreen /tmp/stellarium-review-build/plugins/MeteorShowers/src/test/testMeteorShowers` — 3 passed, including the empty-list regression.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` — 42/42 passed.

The regression constructs a record with the required keys and an empty activity list, then checks that its status is `INVALID`. No screenshot applies to this catalog-validation path.
