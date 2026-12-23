---
type: PlanningItem
acceptance:
- id: A1
  text: The finding at src/count.py:26-28 and src/count.py:36-39 is closed, or the note says why it stays
achieves:
- REQ-DM-001
id: PI-DM-002
itemType: task
metadata:
- kind: code
  type: Hobsmith::WorkItem
  writes:
  - src/count.py
  - tests/test_count.py
name: Close the open findings of the review of PI-DM-001
status: done
evidence:
- commit: bfa557af611a
- criterion: A1
  path: repo:tests/test_count.py
---

The review of PI-DM-001 passed and its result is merged, with these findings open. Close each one, or say in the result why it should stay as it is:

- [minor] src/count.py:26-28 and src/count.py:36-39: Two error branches the author added beyond the item's scope have no test coverage: the usage branch (wrong number of arguments) and the invalid-UTF-8 branch (UnicodeDecodeError). Both work correctly at this commit (verified by hand: usage message and 'not valid UTF-8 text' message on stderr, exit code 1 each), but a refactor could break them silently — e.g. dropping the UnicodeDecodeError handler would replace the friendly message with a traceback. Because: Item A3 requires tests only for an empty file, a file without a last newline, and non-ASCII text, and all three are present and correct, so this is not blocking; it is a maintainability gap in code the author chose to ship. Check: Add two small unittest cases to tests/test_count.py: run count.py with no argument, and with a file containing invalid UTF-8 bytes (e.g. b'\xff\xfe'), asserting exit code 1, non-empty stderr and empty stdout, as test_missing_file already does.

Follow-up of the review of PI-DM-001, by Hobsmith's workflow.

