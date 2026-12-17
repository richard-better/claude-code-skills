[assistant 13:41] The dump is one 2.1 GB XML file. The DOM parser we use for config files would need it all in memory.

[assistant 13:47] Question for the coordinator: may I add `fast-xml-parser` (MIT licence, no dependencies of its own) for a streaming read of the dump? The alternative is a hand-written splitter on `<record>` tags, which I do not trust with CDATA and namespaces. The project rule says to ask before adding a dependency. I will not write the parser either way until I hear back.

[assistant 13:55] Meanwhile: field mapping table for 245, 100, 020, 650 written and tested against 40 hand-picked records (mapped from pre-parsed JSON fixtures).

[assistant 14:05] Meanwhile: dedupe by ISBN with fallback to 001, 22 tests.

[assistant 14:12] Meanwhile: import progress row in the admin with a records-per-second readout.

[assistant 14:20] Meanwhile: resumable import, the job stores the byte offset of the last committed record.

[assistant 14:28] Meanwhile: error report CSV for records that fail mapping.

[assistant 14:34] Meanwhile: docs/imports.md describes the mapping and the dedupe key.

[assistant 14:40] Tidied the fixtures folder and renamed the sample records by control number. 61 of 61 tests at 7d3b0f4.

[assistant 14:43] That is everything around the parser. Parked until I hear back.
