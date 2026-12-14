# Reject incomplete landscape archive installations

Severity: Medium

## Finding

`LandscapeMgr::installLandscapeFromArchive()` logged file-open failures while extracting archive members, ignored short writes, then emitted `landscapesChanged()` and returned the landscape ID. Callers therefore reported success for an incomplete installation.

## Fix

Write each extracted file through `QSaveFile` and require both a full write and a successful commit. On failure, emit the existing write-error signal, return an empty ID, and remove the installation directory if this call created it.

## Validation

`testLandscapeArchiveWriter` passes its complete-write and unwritable-destination cases. `stelMain` compiles with the installer changes.
