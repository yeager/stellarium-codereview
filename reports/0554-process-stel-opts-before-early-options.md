# Process STEL_OPTS before early options

**Severity: Low**

## Defect

`STEL_OPTS` was appended after `parseCLIArgsPreQApp()` and `StelFileMgr::init()`. Options that must be handled before Qt startup, including `--scale-gui` and `--user-dir`, were therefore ignored when supplied through the environment variable.

## Fix

Append `STEL_OPTS` to the argument list before applying the scale factor and parsing pre-application options.

## Validation

Built `stellarium`. A launch with `STEL_OPTS="--user-dir <path> --version"` created the requested user directory before exiting.
