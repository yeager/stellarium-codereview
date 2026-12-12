# Parse inline comments in OBJ and MTL files

Severity: Medium

The OBJ and MTL readers only treated `#` as a comment marker when it began a token. Standard inline comments were therefore parsed as record data: valid vertex and face records could fail, and an MTL `newmtl` name could include its comment, preventing `usemtl` from finding the material. An OBJ comment ending in `\\` could also be mistaken for a continued record.

Strip comments from each physical line before tokenization and before checking for continuation. Add regression cases for inline comments in OBJ and MTL records and a backslash at the end of a comment.

Validation: Before the fix, the OBJ comment and continuation regression cases failed to load; the MTL case also failed to select the named material. After the fix, `stelMain` built and all 24 `testStelOBJ` QtTest entries passed with Qt 6.11.2 / GCC 15.3.0.
