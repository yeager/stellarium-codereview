# Retranslate the Time Navigator planetary tab

**Severity: Low**

## Defect

The Planetary Events tab creates its labels, headings, and tooltips dynamically in `buildPlanetaryTab()`. Language changes call `retranslate()`, but that method only retranslates the generated UI and About text. The dynamic tab therefore remains in the previous language.

## Reproduction

Open Time Navigator, note the Planetary Events tab, and change the application language. Static controls and About text update, while the planetary group headings, event labels, and tooltips retain their previous language.

## Fix

Rebuild the dynamic tab during retranslation after removing its existing contents.

## Validation

- Build `TimeNavigator-static` — passed.
- Code-path review confirmed the language-change slot now rebuilds the dynamic labels from the active translator.
