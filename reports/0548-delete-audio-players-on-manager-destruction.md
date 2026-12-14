# Delete audio players when the manager is destroyed

**Severity: Low**

## Defect

`StelAudioMgr` stopped each loaded `QMediaPlayer` during destruction, then removed its pointer from the map without deleting the player. The player and its media resources therefore outlived the manager.

## Fix

Delete each player after stopping it and before removing the map entry.

## Validation

Built `stelMain` with Qt 6.11.2 and media support enabled.
