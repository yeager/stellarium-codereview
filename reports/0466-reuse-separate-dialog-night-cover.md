# 0466: Reuse the separate dialog night cover

Severity: Low

`StelDialogSeparate::setVisible(true)` allocated a new `NightCover` every time a separate dialog was opened. The pointer was overwritten, leaving earlier child overlays visible and inaccessible to `updateNightModeProperty()`. Reopening a dialog in night mode could therefore leave a red tint after night mode was disabled. The initial cover was also created after the first night mode update, so its initial visibility could be stale.

Create the cover once and synchronize its visibility with the current night mode whenever the dialog is shown.

Validation: `stelMain` built successfully with Qt 6.11.2 and GCC 15.3. Manual reproduction: open a separate dialog, enable night mode, close and reopen the dialog, then disable night mode; the dialog should no longer retain a red overlay.
