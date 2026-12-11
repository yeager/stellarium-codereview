# Skip malformed ISO 639 language records

## Finding

`StelTranslator::initIso639_1LanguageCodes()` split each non-comment row while skipping empty fields, then read fields 0 and 2 without checking the number of fields. A malformed or truncated row could access a missing field and interrupt translator initialization.

## Change

Skip rows unless they contain exactly three fields. Valid rows continue to populate the ISO 639 language-name map.

## Validation

- `cmake --build /tmp/stellarium-review-build --target testStelTranslator -j6` — passed.
- `QT_QPA_PLATFORM=offscreen /tmp/stellarium-review-build/src/testStelTranslator` — 3 passed; malformed rows were skipped and the following valid row was loaded.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` — 43/43 passed.

No screenshot applies to this initialization parser.
