# Respect the search length-sorting setting

## Defect

Search matches were sorted by name and then always sorted by length. The length comparator was unstable for equal-length names, so the preceding alphabetical order was not guaranteed. The “Use sorting by string length” setting affected recent searches but did not control ordinary matches.

## Change

Sort ordinary matches alphabetically when the setting is off. When enabled, sort by length while preserving alphabetical order among ties. Recent searches use a stable length sort, preserving recency for equal-length names.

## Verification

- Regression tests cover alphabetical order with length sorting off, length order with alphabetical ties when on, and recency order for equal-length recent results.
- Built the full `buildTests` target with Qt 6.11.2 and GCC 15.3.0.
- The focused test passes; all 53 CTest tests pass.

No screenshot is needed for search-result ordering.
