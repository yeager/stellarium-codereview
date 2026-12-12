# Reject malformed command-line sky dates

Severity: Low

The `--sky-date` regular expression was unanchored, so it accepted a date embedded in unrelated text. Its independent optional hyphens also accepted mixed forms such as `2024-0131`, even though the CLI supports compact `yyyymmdd` and dashed `yyyy-mm-dd` input.

The parser now accepts only a complete compact or dashed date, with an optional leading minus for BCE years. Unrecognized values are ignored and leave the current date in place.

Validation: `stelMain` and `testCLIDate` built with Qt 6.11.2 / GCC 15.3.0. All 3 QtTest entries passed. The test covers both formats, a negative year, embedded text, and mixed separators.
