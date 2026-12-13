# 0439 — Reject stale automatic location results

**Severity: Medium**

An IP or operating-system location lookup can finish after the user has selected another observer location. Its result then replaces the newer selection. Repeated lookups can also complete out of order. The permission callbacks on Qt 6.6 and later can start a provider request after the user has already changed location.

Each lookup now carries a generation and the current observer-target revision. Permission, provider, and network callbacks check both values before continuing or applying a result. Starting a newer lookup invalidates and cancels earlier work; leaving IP-query mode cancels it as well. Startup lookup starts after the initial observer exists, and the return-to-home lookup starts after its fallback move.

## Validation

- StelCore.cpp, StelLocationMgr.cpp, and LocationDialog.cpp compiled with the configured CMake build rules.
- testLocationLookupContext passed 5/5 cases for current, superseded, and observer-changed requests.
- The patch applied to the series state after patch 0438; all eight changed files matched the patch result.
- git diff --check passed.
- Platform permission and provider interaction was not exercised end to end.
