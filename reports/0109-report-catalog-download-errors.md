# Report catalog download errors

## Finding

Six catalogue download handlers return immediately after a network error or empty response. They clear the reply pointer but leave the update state unchanged. Modules that started in `Updating` stay in that state, and their dialogs receive no state-change signal. The update timer then reaches the existing `Updating` guard and refuses another attempt. The dialogs already handle `DownloadError`.

## Fix

Set `DownloadError` and emit `updateStateChanged` before returning from each error path. This applies to Exoplanets, Meteor Showers, Novae, Pulsars, Quasars and Supernovae.

## Validation

Built `Exoplanets-static`, `MeteorShowers-static`, `Novae-static`, `Pulsars-static`, `Quasars-static` and `Supernovae-static` with Qt 6.11.2 and GCC 15.3.0. A standalone Qt Network probe against `127.0.0.1:1` produced `ConnectionRefusedError` with zero available bytes, matching the handled failure condition.

The probe did not instantiate the six plugins or exercise their private completion handlers. No automated plugin-level regression test was available in this patch.
