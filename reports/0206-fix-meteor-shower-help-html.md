# Fix malformed meteor-shower help HTML

## Problem

The Meteor Showers plug-in builds this help fragment in `plugins/MeteorShowers/src/gui/MSConfigDialog.cpp`:

- The introduction opens a paragraph and starts a definition list before closing the paragraph. A `<dl>` is block content and must not be nested inside a `<p>`.
- The final marker description is opened with `<dd>` but closed with `</dt>`.
- A trailing `</p>` after `</dl>` attempts to close the paragraph around the list.

This produces malformed HTML. The Transifex source string retains the same malformed markup, which is why the otherwise valid Swedish translation triggers the HTML-tag mismatch check.

## Fix

Close the introductory paragraph immediately after “It has three types of markers:”. Keep the definition list outside the paragraph, remove the trailing paragraph close after the list, and close the final description with `</dd>`.

## Validation

The patch is based on Stellarium revision `fbc3442a02e3bf33df6fccb0284cd010814b2058` and is checked with `git apply --check` against that source revision. This is a markup-only change.
