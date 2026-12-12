# Pad short TLE buffers

## Finding

`gSatWrapper` passed mutable `QByteArray::data()` buffers to `twoline2rv()`, which writes fixed columns through index 68. The wrapper truncated inputs longer than 130 bytes but did not ensure that shorter inputs had enough storage. A truncated TLE line could therefore make the parser write beyond its buffer.

## Change

Keep the 130-byte maximum and pad each input to at least 69 bytes before calling the parser.

## Validation

Built `testSatellites` with Qt 6.11.2. The regression checks short and empty input buffers are padded to 69 bytes, valid 69-byte input is unchanged, and the existing satellite tests pass: 22 passed, 0 failed. `git diff --check` passed. The test verifies buffer sizing; it does not validate orbital results for malformed TLEs.
