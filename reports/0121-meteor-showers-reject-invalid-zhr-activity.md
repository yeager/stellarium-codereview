# Reject invalid meteor shower ZHR activity

## Finding

`calculateZHR()` reads `m_activity.variable.at(0)` whenever the effective ZHR is nonpositive. Activity rows with a missing or invalid fixed ZHR can leave the variable list empty; the first generic row is not inherited from another row. Such a catalog entry can therefore trigger an out-of-range access while calculating meteor rates.

## Fix

After generic activity values have been inherited, reject any row whose effective rate is neither positive nor a valid variable rate (`zhr == -1` with two nonnegative values). The shower remains invalid and is not activated.

## Validation

- Scanned all 44 built-in meteor shower records after applying the same generic-row inheritance; all effective rates are valid.
- Built and ran `testMeteorShowerActivity`: 4 passed, 0 failed.
- `MeteorShower.cpp` compiled. The `MeteorShowers-static` archive step failed in this environment when `ar` received SIGBUS while writing under `/tmp`, so the plugin archive and its linked test executable could not be completed.
