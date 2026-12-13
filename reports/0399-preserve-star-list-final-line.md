# Preserve the final star type list entry

**Severity: Low**

`StarMgr::initStringListFromFile()` removed one character from every line, assuming `readLine()` always returned a newline terminator. When a configured spectral or object-type file ended without a newline, the final entry lost its last character; a one-line file containing `K` loaded as an empty value.

The reader now removes only present LF or CRLF line endings. Other entry characters are preserved.

Validation: `stelMain` and `testStarMgrStringList` built successfully. The focused CTest passed (1/1), covering a final line without a newline and LF/CRLF line endings.
