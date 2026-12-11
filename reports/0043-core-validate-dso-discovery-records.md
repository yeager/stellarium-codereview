# Validate DSO discovery records

## Finding

`NebulaMgr::loadDSODiscoveryData()` reads three tab-separated fields using `QStringList::at()` without checking the field count. A truncated row can cause out-of-range access while loading discovery metadata.

## Change

The loader now accepts only records with exactly three fields and skips malformed rows before accessing them. Empty field values remain accepted, matching the existing data handling.

## Validation

- `testNebulaCatalogRecords`: 5 passed, covering one- and two-field records, extra fields, and valid three-field records with optional empty values.
- Full CTest suite: 40/40 passed.
- The bundled `nebulae/default/discovery.dat` contains three tab-separated fields in each data row.

The regression tests exercise the field-count check directly; they do not call the full loader with a deliberately malformed file.
