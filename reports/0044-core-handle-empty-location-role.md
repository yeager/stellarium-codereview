# Handle empty location roles

## Finding

`StelLocation::createFromLine()` reads `splitline.at(3).at(0)` before checking whether the role field is empty. The later null check shows that an empty role is expected to fall back to `X`, but the code reaches an out-of-range `QString::at()` first. A Qt debug-mode reproduction of that access triggers an assertion and aborts.

## Change

The parser trims the role field, uses `X` when it is empty, and uppercases the first character otherwise.

## Validation

- `testLocationDistance`: 5 passed, including an empty-role row.
- Full CTest suite: 40/40 passed.
- Before-fix Qt debug-mode reproduction: `QString().at(0)` triggered the Qt assertion and exited with status 134.
