# Validate GCVS records before field access

## Finding

`StarMgr::loadGcvs()` reads twelve tab-separated fields with `QStringList::at()` after checking only that the HIP field converts to a number. A truncated row can reach an out-of-range field access and terminate catalog loading. The bundled `gcvs.cat` uses twelve columns; several trailing columns are legitimately empty, so empty values must remain supported.

## Change

The new parser requires twelve fields and a valid HIP identifier before constructing a `varstar`. The loader skips rows that fail this check. Existing handling of optional empty fields and all other field conversions is preserved.

## Validation

- `testStarCatalogRecords`: 7 passed, including truncated rows and a valid row with an empty optional field.
- Full CTest suite: 39/39 passed.
- Bundled compressed catalog: 49,992 data rows; every data row has twelve tab-separated fields.

The regression tests exercise the parser directly. They do not invoke the loader with a deliberately corrupted compressed file.
