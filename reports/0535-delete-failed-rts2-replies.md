# Delete failed RTS2 replies

Severity: Medium

## Finding

`TelescopeClientJsonRts2::replyFinished()` handles finished network errors by returning before scheduling the reply for deletion. The ordinary success path schedules deletion, but failed replies remain as children of the network manager. Repeated connection failures or rejected commands can retain one reply object per request until the client is destroyed.

## Fix

Schedule deletion in both error return paths, including the read-only command error case.

## Validation

Built `TelescopeControl_Rts2` successfully. The lifecycle behavior follows the existing success-path `deleteLater()` call. No RTS2 client test harness exists in this series, so no automated network-error regression test is claimed.
