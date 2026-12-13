# Escape Satellite flare CSV fields

**Severity: Medium**

## Defect

The Iridium flare CSV exporter wrote translated headers and cell text without CSV quoting. A comma in a satellite name or header created extra columns; quotes or line breaks could corrupt records.

## Fix

Escape headers and cell values using CSV quoting, double embedded quotes, and use a plain comma as the field separator.

## Validation

Built `testSatellites` and `stellarium`. The full Satellites test executable passed 29 tests, including cases with commas, quotes, and line breaks.
