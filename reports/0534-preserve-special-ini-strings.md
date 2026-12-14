# Preserve special strings in INI roundtrips

Severity: Medium

## Finding

The custom INI writer emitted string values without escaping content that the reader treats as syntax. A `#` preceded by whitespace starts a comment, surrounding whitespace is trimmed, and line breaks split values into separate records. Saving and reopening settings therefore changed the stored string.

## Reproduction

Roundtrip these values through `writeStelIniFile` and `readStelIniFile`: `value #suffix`, `  value  `, and `first line\nsecond line`. Before the fix, the comment suffix and surrounding spaces were lost, while the line break truncated the value.

## Fix

Encode values requiring preservation as UTF-8 Base64 with a reserved marker. Decode marked values when reading. Values beginning with the marker are themselves encoded to keep literal marker text reversible.

## Validation

Built `testStelIniParser` and ran the complete target: 10 passed, 0 failed. The four roundtrip cases cover comment-like text, surrounding whitespace, line breaks, and literal marker text.
