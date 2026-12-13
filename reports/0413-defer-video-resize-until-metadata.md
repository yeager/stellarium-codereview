# Defer proportional video resizing until metadata is available

**Severity: Medium**

Qt 6 initializes a newly loaded video with a valid `200×200` placeholder resolution. A proportional resize requested before video metadata arrives therefore used a square aspect ratio and cleared the pending resize flag. When the actual resolution arrived, the requested frame size was never recalculated. Qt 5 used an invalid size before metadata, so its resize path already deferred this request.

The manager now tracks whether resolution metadata is available separately from the stored `QSize`. Proportional resize requests remain pending until a valid resolution arrives; resolution getters no longer expose the Qt 6 placeholder. The popout path uses the same sizing helper and also handles native-size requests in width-by-height order.

Regression tests cover deferral for each proportional-size form and sizing a 1920×1080 source at 640×360 or native resolution.

Validation: built `stelMain` and `testVideoResize` with Qt 6. CTest passed (1/1).
