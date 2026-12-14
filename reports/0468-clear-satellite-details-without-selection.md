# 0468: Clear satellite details when selection is empty

Severity: Low

When the Satellites list selection became empty, `updateSatelliteData()` enabled the detail editor and returned without clearing it. The previous satellite's identity, TLE and metadata remained visible and editable even though no item was selected.

Handle the empty selection before enabling the editor. Reset the detail panel to its existing read-only, empty state and return.

Validation: `Satellites-static` built successfully. Manual reproduction: select a satellite, then clear the list selection; the detail fields should be empty and disabled.
