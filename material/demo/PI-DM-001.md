---
type: PlanningItem
id: PI-DM-001
name: "Count lines, words and characters of a file"
status: done
itemType: task
achieves: [REQ-DM-001]
acceptance:
  - id: A1
    text: "`python3 src/count.py FILE` prints lines, words and characters, separated by one space"
  - id: A2
    text: "A file that does not exist gives a message on standard error and exit code 1"
  - id: A3
    text: "Unit tests cover an empty file, a file without a last newline, and non-ASCII text"
metadata:
- type: Hobsmith::WorkItem
  kind: code
  writes: ["src/count.py", "tests/test_count.py"]
evidence:
  - commit: 4e6024687275
  - criterion:
    - A1
    - A2
    path: repo:src/count.py
  - criterion:
    - A1
    - A2
    - A3
    path: repo:tests/test_count.py
---

Write `src/count.py`, using only Python's standard library, and its unit tests in `tests/test_count.py` with `unittest`.
Characters are Unicode characters of the UTF-8 text, not bytes. A line is what ends in a newline, as `wc -l` counts.
