# Accept negative asteroid Julian epochs

**Severity: Low**

## Defect

The epoch parser initialized its ordering check to JDE 0. This rejected any otherwise valid table whose first Julian Date was negative, even when later epochs were strictly increasing.

## Fix

Apply the strict-increase check only after the first epoch has been read.

## Validation

Added a regression using epochs -1000 and -999. It failed before the fix and passed after it. Built and ran `testAsteroidElementsParser`; all five tests passed.
