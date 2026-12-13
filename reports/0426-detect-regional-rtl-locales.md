# Detect right-to-left regional locales

**Severity: Medium**

`isAppRTL()` and `isSkyRTL()` searched the full locale name inside a space-separated language list. Locale names such as `ar_EG`, `fa_IR`, and `he_IL` therefore failed RTL detection.

The detection now extracts the language subtag before `_` or `-` and compares it against the RTL language codes. Both application and sky language checks use the same helper.

Validation: a Qt 6 Core harness passed for `ar_EG`, `fa-IR`, `ckb_IQ`, and `he_IL`, and rejected `fr_FR` and `xar_EG`. `StelLocaleMgr.cpp` compiled in the configured build. The full `stelMain` target stopped at an unrelated existing `SearchDialog.cpp` error: `StelJsonParser::writeAtomically` is undeclared.
