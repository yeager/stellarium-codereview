# Reject truncated DSO catalog records

**Severity: Low**

`Nebula::readDSO()` did not check the stream status after reading a binary catalog record. If a valid compressed catalog ended partway through a record, the loader could append an object populated from incomplete data.

`readDSO()` now reports stream failure before processing the record, and `NebulaMgr::loadDSOCatalog()` stops without appending that object. The regression test passes a truncated serialized record and checks that it is rejected.

Validation: the `testNebulaCatalogRecords` target built successfully. The focused regression test passed, and CTest passed (1/1).
