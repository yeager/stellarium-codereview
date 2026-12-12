# Parse tab-separated HiPS status values

## Finding

HiPS defines `hips_status` as a blank-separated list of words. The survey-list parser searched for `public` by splitting only on literal spaces. When a status value used tabs, the complete value remained one token and the public survey was omitted. The IVOA HiPS specification lists blank-separated values such as `public master clonable` ([HiPS 2.0](https://ivoa.net/documents/HiPS/20260501/WD-HiPS-2.0-20260501.html)).

## Change

Normalize whitespace before checking for the `public` status token. Add regression tests for tabs, repeated spaces and private surveys.

## Verification

- Built `stelMain` and `testHipsStatus` with Qt 6.11.2 and GCC 15.3.0.
- `testHipsStatus`: 4 QtTest cases passed, including setup and cleanup.
- `git diff --check` passed.
