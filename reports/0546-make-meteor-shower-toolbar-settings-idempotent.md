# Make MeteorShowers toolbar settings idempotent

Severity: Low

## Finding

`MeteorShowersMgr::loadConfig()` can call `setShowEnableButton(true)` or `setShowSearchButton(true)` more than once, including during Restore Defaults. Each call added another toolbar button for the same action. Hiding the button removed only one instance, leaving a visible duplicate after the preference was disabled.

## Fix

Initialize both visibility states as false so the first configuration load creates enabled buttons. Return early when a setter receives its current state, preventing repeated true or false calls from changing the toolbar again.

## Validation

The MeteorShowers static plugin builds. The repeated-load path and hide behavior were checked against `BottomStelBar::addButton()` and `hideButton()`.
