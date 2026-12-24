# The material

- `brief.md`: what the owner wants. Start here.
- `state.md`: what works, what does not, what was tried.
- `manual.md`: the whole manual of Hobsmith, as `hobsmith guide all` prints it. Long; search it.
- `security.md`, `contributing.md`: as in Hobsmith's repository.
- `fonts/`: free faces for the pages (Alegreya, Alegreya Sans, Vollkorn, Piazzolla, Grenze Gotisch, Source Sans 3, Atkinson Hyperlegible Next, Commit Mono), each with its licence.
- `demo/`: a real run of 23 December 2026, nothing changed but private paths and the name of a person. One person wrote `REQ-DM-001.md` and `PI-DM-001.md`; everything after that was done without them, by one
  local model (`qwen4-35b`) on a desktop computer.
  - `drive.log`: what `hobsmith drive` printed, from the start to the end: 563 seconds, two merged results.
  - `history-1.txt`, `history-2.txt`: every step of the two items with its time. The first lines of `history-1.txt` are earlier starts that failed: the sandbox did not work on this Ubuntu, and then the test had
    hidden the settings of OpenCode, so that it did not know the model. The run in `drive.log` begins at 10:01:23.
  - `PI-DM-002.md`: a work item that no person wrote: the workflow made it of a remark that the review of the first one had left open. Its first result was sent back by the review, the second was merged.
  - `count.py`, `test_count.py`: what the agent wrote. `test_start.py` stood there before. All 11 tests of the project pass: 10 in `test_count.py` and 1 in `test_start.py`.
  - `results.txt`: the messages of the merged results, with the evidence for each acceptance criterion and the review.
  - `git-log.txt`: the history of the repository.
- `screens/`: pictures of `hobsmith web` during that run, 1200 pixels wide: `page-light.png` and `page-dark.png` (1284 high), and `technical-dark.png` (1000 high), the technical view of `PI-DM-002` while its
  second review ran.
- `planning.md`: where the work items come from, with the plan of this very site and how often it was sent back.
- `extending.md`, `extending-manual.md`: the ways to extend Hobsmith, with three real examples, and the topic of the manual on it.
- `not-only-code.md`: how it works for work that is not software, with this site as the case.
