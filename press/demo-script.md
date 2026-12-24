<!--
Where it goes: a film of 90 seconds, for the page https://hobsmith.work/demo/ and for the owner's posts that want a picture that moves. It is a draft: the owner records it, changes it, or does not.
What the owner checks first:
- Every image is a real screen of the run of 23 December 2026 in material/demo/ and material/screens/. Nothing is staged but shots 2 and 3, which show the two files a person wrote, as they stand.
- No shot shows the name of the model: the log lines and crops below were chosen so. Keep it so if you change a crop; the brief keeps models off the site.
- Fill in or cut each [owner: …].
- The facts behind each row are named in comments like <!- - F-012 - ->; they stand in facts/facts.toml. They are not shown in the film.
-->

# The run, in 90 seconds: script of the demonstration

One person wrote two files: a requirement and a work item. Everything after that ran on its own, on a desktop computer, and ended with two merged results. This film shows that run, as it was logged. <!-- F-047 F-048 F-049 -->

[owner: whose voice speaks the words: yours, or none, with the captions alone. If you were the person who wrote the two files, say "I wrote" where the first three shots say "a person".]

## How to record it

The sizes are written as code, so that they can be copied as they stand.

- **Frame**: `1920 × 1080`, `30` frames a second. Each shot is a still or a slow scroll; nothing moves fast, so a phone keeps up.
- **Terminal**: a light theme with dark text, `80` columns by `22` rows, Commit Mono at `40 px`. Run the commands under "Commands" below from a checkout of this site's repository. Clear the screen before each shot, and record only the output, not the prompt.
- **Editor** (the second and third shot): any editor with a light theme, Commit Mono at `40 px`, line wrap on, no sidebar or tabs.
- **Pictures** (the two shots of `hobsmith web`): the files in `material/screens/`, cropped to the rectangle given (x, y, width, height in the picture's own pixels) and scaled to the frame's width.
- **Captions**: Alegreya Sans at `56 px`, dark ink blue on a pale band across the bottom fifth. Each caption stands for the whole shot. The film must make sense without sound.
- **Clock**: from the fourth shot on, the time of the log stands in the top right corner, Commit Mono at `40 px`. A time jump shows nowhere else.
- **Sound**: the voice only. No music.
- **Speed**: `182` spoken words; at `2.3` words a second that is `79` seconds of speech in `90` seconds of film, and each line fits its shot.

## The shots

| Time | What is seen | What is said | Caption |
|---|---|---|---|
| 0:00–0:07 | The end of the drive log: two lines, `passed PI-DM-001 hobsmith/PI-DM-001` and `passed PI-DM-002 hobsmith/PI-DM-002`. Command 1. | "Two results, merged. A person wrote two files; everything after that ran on its own." | A real run, 23 December 2026, on a desktop computer. <!-- F-047 F-048 F-049 --> |
| 0:07–0:13 | The requirement, open in the editor, held still. File: `material/demo/REQ-DM-001.md`. | "First, one requirement in a text file: count lines, words and characters." | Written by a person: the requirement <!-- F-397 --> |
| 0:13–0:19 | The work item, open in the editor; scroll slowly from `acceptance:` to the end of A3. File: `material/demo/PI-DM-001.md`. | "Then one work item, with three things that must hold. Then it runs." | Written by a person: the work item, with 3 acceptance criteria. From here on, no person. <!-- F-395 F-048 --> |
| 0:19–0:28 | Three lines of the history: the start, the first result, and `→ incomplete A1: …`. Command 4. Clock: 10:02:39 | "The first result comes back, and Hobsmith sends it back unread: its evidence names tests that are not files." | 10:02:39 · Sent back before anyone read it <!-- F-389 F-390 F-056 F-349 --> |
| 0:28–0:34 | Five lines: attempt 6 ends, `check tests pass`, `gate → pass`. Command 5. Clock: 10:02:51 | "Twelve seconds later the same session has fixed it, and the tests pass." | 12 seconds later: done, tests pass <!-- F-390 F-391 F-350 --> |
| 0:34–0:44 | Two sentences of the review of PI-DM-001. Command 6. Clock: 10:05:46 | "Then a second session reviews it. It runs the code itself and breaks copies on purpose, to see the tests notice." | The review: a second session, which did not write it <!-- F-132 F-344 F-392 --> |
| 0:44–0:53 | The verdict and the merge of PI-DM-001, ending on `its open findings are in PI-DM-002`. Command 7. Clock: 10:05:47 | "It passes and is merged. The one thing it left open becomes a new work item, which no person wrote." | Merged. Its open finding becomes a new work item. <!-- F-342 F-346 F-393 F-050 --> |
| 0:53–0:59 | The new item: the finding it was made of, and its last line, `Follow-up of the review of PI-DM-001, by Hobsmith's workflow.` Command 8. Clock: 10:05:47 | "Its task: test two error messages that had no tests." | PI-DM-002, written by the workflow <!-- F-139 F-396 F-233 --> |
| 0:59–1:08 | The trace of PI-DM-002 in the technical view of `hobsmith web`: the row of review #1, `revise → author`, in orange, with the start of its reason; the caption carries the rest. Picture: `material/screens/technical-dark.png`, crop 18, 716, 1150, 144. Clock: 10:08:33 | "Its first result is sent back by the review: those tests would still pass if the program crashed." | 10:08:33 · Sent back: the tests would pass on a crash <!-- F-235 F-394 F-138 --> |
| 1:08–1:16 | The running item on the page of `hobsmith web`, taken while the second review ran, after 10:09:27: its title and `Done. The blocking finding is fixed`, with `assertIn("usage", …)` and `assertNotIn("Traceback", …)`. Picture: `material/screens/page-light.png`, crop 264, 230, 672, 110. Clock: 10:09:27 | "The second try checks the message itself, and the review breaks the code again to prove it." | Second try: the tests read the message. The review breaks the code to check them. <!-- F-236 F-052 --> |
| 1:16–1:22 | The last lines of the history: `review pass {}` and the merge, then the two `passed` lines of the drive log. Command 11. Clock: 10:10:46 | "Pass, no findings. Both merged, five hundred and sixty-three seconds after the start." | 10:10:46 · Both merged. 563 seconds from start to end. <!-- F-237 F-238 F-347 F-049 --> |
| 1:22–1:30 | A plain card, no picture: the address large, the rest below it. Hold it the whole 8 seconds. | "It's open source. Start at hobsmith dot work, slash getting started." | hobsmith.work/getting-started/ · The whole run, line by line: hobsmith.work/demo/ · Before you try it: after `hobsmith init`, OpenCode, Pi, Antigravity and Muse Code run without a sandbox. <!-- F-123 F-353 --> |

## Commands

Each prints exactly what its shot shows. `cut` drops the right-hand end of a long line and `fold` wraps one; nothing else in the log is changed.

### Command 1

```sh
sed -n '18,19p' material/demo/drive.log
```

### Command 4

```sh
sed -n '16,18p' material/demo/history-1.txt | cut -c1-80
```

### Command 5

```sh
sed -n '19,23p' material/demo/history-1.txt | cut -c1-80
```

### Command 6

```sh
grep -o 'I verified each acceptance criterion[^.]*\.\|The test suite can fail: I mutation-tested[^—]*caught' material/demo/results.txt | fold -s -w 78
```

### Command 7

```sh
sed -n '6,8p' material/demo/drive.log | fold -s -w 78
```

### Command 8

```sh
grep -o 'Two error branches[^:]*:[^)]*)[^)]*)' material/demo/PI-DM-002.md | fold -s -w 78
tail -n 1 material/demo/PI-DM-002.md
```

### Command 11

```sh
sed -n '16,18p' material/demo/history-2.txt | cut -c1-80
sed -n '18,19p' material/demo/drive.log
```

## Before it goes out

- Read the spoken lines aloud against a clock. Each must end before its shot does; if one does not, cut words, not seconds.
- Watch it once with the sound off, and once on a phone.
- [owner: whether the film goes on https://hobsmith.work/demo/ itself, and where else you post it.]
