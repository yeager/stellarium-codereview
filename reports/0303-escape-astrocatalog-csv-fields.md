# Escape AstroCalc CSV fields

**Severity: Medium**

## Defect

AstroCalc CSV export wrote cell text without CSV quoting. A comma in an object name or other cell was interpreted as a column separator; quotes and line breaks could also corrupt records. Headers were quoted only when they contained a comma, without escaping embedded quotes.

## Fix

Quote fields containing commas, quotes, or line breaks, and double embedded quotes. Apply the same encoding to headers and data cells. Use a comma as the field delimiter.

## Validation

Built `testAstroCalcCsv` and `stellarium`. The focused test passed 4 tests, including comma, quote, LF, and CR cases.
