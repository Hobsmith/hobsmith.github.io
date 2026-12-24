+++
title = "A real run: sent back twice, then merged"
description = "One evening's run from its own log: what a person wrote, what the agents did alone, what the review sent back, and the code that was merged."
weight = 40
[extra]
nav = "The run"
+++

{{ <fact id="F-013" text="Hobsmith takes work items from a Syscribe model, has AI agents do them, checks and reviews every result, and merges what passes." /> }} This page follows one such run from its own log; [How it works](@/how-it-works.md) tells the path of a work item in general.

{% <fact id="F-047 F-048 F-049"> %}
On 23 December 2026 a person wrote one requirement and one work item for a small Python tool, and started Hobsmith. Everything after that was done without them, by one local model on a desktop computer. The run took 563 seconds and ended with two merged results. Nothing on this page is changed but private paths and the name of a person.
{% </fact> %}

<figure data-fact="F-057"><a class="shot-link" href="/img/run-web-light.png"><picture><source srcset="/img/run-web-dark.png" media="(prefers-color-scheme: dark)"><img src="/img/run-web-light.png" alt="The page of hobsmith web during the run. Running now: PI-DM-002, Close the open findings of the review of PI-DM-001, at its review for 3 minutes. Below it the steps Author, Automatic checks, Review and Merge, with a line from Review back to Author marked changes needed. Under Finished lately: PI-DM-001, Count lines, words and characters of a file, done." width="720" height="1240"></picture></a><figcaption><code>hobsmith web</code> during the run. The second work item is at its review; the line from Review back up to Author is the way its first result had already gone. The first item stands under “Finished lately”.</figcaption></figure>

[Read the whole log](#the-whole-log), or follow it below, step by step.

## The person wrote two files

{% <fact id="F-048 F-012"> %}
Both are plain text files in the project's Syscribe model, which keeps requirements and work items in a git repository. The requirement says what the tool shall do:
{% </fact> %}

```text
When it is given the path of a text file, the tool shall print the number of lines, words and characters of that file, in this order,
separated by one space.
```

The work item says how the result will be checked, and which files the agent may write:

```yaml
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
```

## Two starts failed before the run began

The history of the first item keeps them, above the run that worked:

```log
2026-12-23 09:59:27  ── run started (code)
2026-12-23 09:59:27  ── error OpenCode runs only inside bubblewrap, and bubblewrap does not work on this machine (on Ubuntu: an Ap
2026-12-23 09:59:46  ── run started (code)
2026-12-23 09:59:47    attempt author 1 (author) ended agent_error
2026-12-23 09:59:47  author       → failed     the agent ended without a result (the agent exited abnormally)
2026-12-23 09:59:48    attempt author 2 (author) ended agent_error
2026-12-23 09:59:48  author       → failed     the agent ended without a result (the agent exited abnormally)
2026-12-23 09:59:49    attempt author 3 (author) ended agent_error
2026-12-23 09:59:49  author       → failed     the agent ended without a result (the agent exited abnormally)
2026-12-23 09:59:50    attempt author 4 (author) ended agent_error
2026-12-23 09:59:50  author       → failed     the agent ended without a result (the agent exited abnormally)
2026-12-23 09:59:50  author       limit of 4 visit(s) → failing
2026-12-23 09:59:50    check failure-rules go_on
2026-12-23 09:59:50  failing      → go_on      every attempt broke off without a result: the agent or its service failed, not the item
2026-12-23 09:59:50  ── exhausted every attempt broke off without a result: the agent or its service failed, not the item
```

{% <fact id="F-338 F-040 F-339 F-112"> %}
The first start stopped at once. OpenCode, the coding agent that does the work in each session, runs only inside bubblewrap, the sandbox that Hobsmith confines it with. On a standard Ubuntu, AppArmor, the system's own guard, forbids what bubblewrap needs. A person then either allows bubblewrap in AppArmor, or lets the agent run unconfined. The history of the project shows which way this run took, between its first start and its second (newest first):
{% </fact> %}

```text
b73f18e the owner: No sandbox
3d6f528 Hobsmith: PI-DM-001: released by Hobsmith
3cd700a Hobsmith: PI-DM-001: claimed by Hobsmith
a02923b the owner: Start
```

{% <fact id="F-039 F-041"> %}
Without the sandbox, the agent can do whatever you can do on that computer. A computer for AI work alone limits what it can reach, but not all: it can still reach your network at home, and every sign-in and key stored on that computer.
{% </fact> %}

{% <fact id="F-054 F-340"> %}
The second start broke off four times: the test had hidden the settings of OpenCode, so that it did not know the model. After four attempts, Hobsmith stopped and wrote down why: the agent or its service failed, not the item.
{% </fact> %}

## The first result was sent back before anyone read it

{% <fact id="F-341 F-056 F-349"> %}
The run in the log begins at 10:01:23. The agent's first result named its tests as Python names, and the evidence for an acceptance criterion must be a file or an element of the model. Hobsmith checked that itself and sent the result back:
{% </fact> %}

{{ <logline text="PI-DM-001: attempt 5 with author (llamacpp/qwen4-35b)" /> }}
{{ <logline text="PI-DM-001: attempt 5 is sent back, as something is missing: A1: `tests.test_count.CountTest.test_counts_lines_words_characters` is neither a file here nor an element of the model; …" back={true} /> }}
{{ <logline text="PI-DM-001: attempt 6 with author (llamacpp/qwen4-35b)" /> }}
{{ <logline text="PI-DM-001: goes on with the session of its last attempt" /> }}

{% <fact id="F-350 F-099"> %}
The next attempt went on in the same session, and named the files. The merged result carries that evidence, one line for each acceptance criterion:
{% </fact> %}

```text
Hobsmith-Evidence: A1 | src/count.py | tests/test_count.py
Hobsmith-Evidence: A2 | src/count.py | tests/test_count.py
Hobsmith-Evidence: A3 | tests/test_count.py
```

## The review ran the code instead of reading the report

{% <fact id="F-132 F-343 F-344 F-342"> %}
The tests passed in the gate, and then a reviewer took the result, in a session of its own. It ran all 9 tests itself, and broke copies of the code on purpose: the tests caught every change to the core behaviour. It passed the result, with one finding that did not block it:
{% </fact> %}

```text
- [minor] src/count.py:26-28 and src/count.py:36-39: Two error branches the author added beyond the item's scope have no test coverage: the usage branch (wrong number of arguments) and the invalid-UTF-8 branch (UnicodeDecodeError). Both work correctly at this commit (verified by hand: usage message and 'not valid UTF-8 text' message on stderr, exit code 1 each), but a refactor could break them silently — e.g. dropping the UnicodeDecodeError handler would replace the friendly message with a traceback.
```

## A remark of the review became a work item

{% <fact id="F-346 F-050 F-139"> %}
No person wrote the second work item. The workflow merged the first result and made its open finding a work item of its own, which says where it came from:
{% </fact> %}

```yaml
name: Close the open findings of the review of PI-DM-001
acceptance:
- id: A1
  text: The finding at src/count.py:26-28 and src/count.py:36-39 is closed, or the note says why it stays

Follow-up of the review of PI-DM-001, by Hobsmith's workflow.
```

## The tests passed with the code broken, so the review sent them back

{% <fact id="F-351 F-345 F-138"> %}
The agent added the two tests, following the finding's Check to the letter. The reviewer deleted the usage branch on a copy of the code, and the new test stayed green: the tests asserted only exit code 1, non-empty stderr and empty stdout, and a Python traceback satisfies all three.
{% </fact> %}

{{ <logline text="PI-DM-002: attempt 1 with author (llamacpp/qwen4-35b)" /> }}
{{ <logline text="PI-DM-002: reviewer 1 with reviewer (llamacpp/qwen4-35b)" /> }}
{{ <logline text="PI-DM-002: reviewer verdict `revise` with 1 finding(s)" /> }}
{{ <logline text="PI-DM-002: the review sent the result back (round 1)" back={true} /> }}
{{ <logline text="PI-DM-002: attempt 2 with author (llamacpp/qwen4-35b)" /> }}

The finding that blocked it ends with what to do:

```text
Check: Strengthen the assertions so a traceback fails: e.g. assertIn('usage', result.stderr) in test_no_argument and assertIn('not valid UTF-8', result.stderr) in test_invalid_utf8_file (or assertNotIn('Traceback', result.stderr) in both). Then repeat the mutation: delete each branch from src/count.py and confirm the corresponding test fails.
```

<figure data-fact="F-348"><a class="shot-link" href="/img/run-technical.png"><img src="/img/run-technical.png" alt="The technical view of PI-DM-002 in hobsmith web, dark. At the top: reviewer #2, model qwen4-35b, running. In the middle the workflow as a graph: Author, try 2 of 4; Gate, ran ×2; Review, live, try 2 of 3; an orange line from the revise diamond back up to Author, marked revise ×1. At the bottom the trace: author done, gate pass, review revise with its reason, author done, gate pass." width="1200" height="1000"></a><figcaption>The technical view of <code>PI-DM-002</code> while its second review ran. Look at the orange line on the left: the way back from the review to the author, taken once (<code>revise ×1</code>). The trace below gives the reason, in the reviewer's own words.</figcaption></figure>

## The second attempt held when the reviewer broke the code

The agent made both tests ask for the message itself, and for no traceback:

```python
    def test_no_argument(self):
        result = subprocess.run([sys.executable, SRC],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        # A traceback would also exit 1 with stderr output, so require the
        # friendly usage message and no traceback (the usage branch).
        self.assertIn("usage", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.stdout, "")
```

{% <fact id="F-052 F-347"> %}
The second reviewer did not take that on trust. It ran the tests on the checkout, deleted each error branch on a copy, saw the matching test fail, and passed the result with no findings:
{% </fact> %}

```text
Verified independently on the checkout (11 tests pass) and by mutation on a copy in (a temporary folder) deleting the 'if len(argv) != 2' branch fails test_no_argument, deleting the 'except UnicodeDecodeError' handler fails test_invalid_utf8_file, and the restored copy is green again.
```

{% <fact id="F-053"> %}
In this run, on that checkout, all 11 tests of the project pass: 10 that the agent wrote in `test_count.py`, and 1 in `test_start.py` that stood there before.
{% </fact> %}

## The code that was merged

This is `src/count.py` as the agent wrote it. The two error branches that the second work item was about are `if len(argv) != 2` and `except UnicodeDecodeError`.

```python
#!/usr/bin/env python3
"""Count the lines, words and characters of a UTF-8 text file.

Usage: python3 src/count.py FILE

Prints three numbers separated by one space: the number of lines, words
and characters. A line is a piece of text that ends in a newline, as
`wc -l` counts it, so a last line without a newline is not counted.
Words are maximal runs of non-whitespace characters, as `wc -w` counts
them. Characters are Unicode characters of the UTF-8 text, not bytes.
"""

import sys


def count(text):
    """Return the (lines, words, characters) of the given text."""
    lines = text.count("\n")
    words = len(text.split())
    characters = len(text)
    return lines, words, characters


def main(argv):
    """Print the counts of the file named in argv[1]; return an exit code."""
    if len(argv) != 2:
        print("usage: count.py FILE", file=sys.stderr)
        return 1
    path = argv[1]
    try:
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
    except OSError as exc:
        print("count.py: {}: {}".format(path, exc.strerror), file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print("count.py: {}: not valid UTF-8 text".format(path),
              file=sys.stderr)
        return 1
    lines, words, characters = count(text)
    print("{} {} {}".format(lines, words, characters))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

## The whole log

{% <fact id="F-049"> %}
This is what `hobsmith drive` printed, from the start to the end: 563 seconds, two merged results.
{% </fact> %}

```run
PI-DM-001: attempt 5 with author (llamacpp/qwen4-35b)
PI-DM-001: attempt 5 is sent back, as something is missing: A1: `tests.test_count.CountTest.test_counts_lines_words_characters` is neither a file here nor an element of the model; A2: `tests.test_count.CountTest.test_missing_file` is neither a file here nor an element of the model; A3: `tests.test_count.CountTest.test_empty_file` is neither a file here nor an element of the model; A3: `tests.test_count.CountTest.test_no_last_newline` is neither a file here nor an element of the model; A3: `tests.test_count.CountTest.test_non_ascii_characters_not_bytes` is neither a file here nor an element of the model
PI-DM-001: attempt 6 with author (llamacpp/qwen4-35b)
PI-DM-001: goes on with the session of its last attempt
PI-DM-001: reviewer 1 with reviewer (llamacpp/qwen4-35b)
PI-DM-001: reviewer verdict `pass` with 1 finding(s)
PI-DM-001: passed; result on branch hobsmith/PI-DM-001 (every gate check passed, and the review passed; merged by the workflow; its open findings are in PI-DM-002)
PI-DM-001: done (its review branch is merged)
PI-DM-002: attempt 1 with author (llamacpp/qwen4-35b)
PI-DM-002: reviewer 1 with reviewer (llamacpp/qwen4-35b)
PI-DM-002: reviewer verdict `revise` with 1 finding(s)
PI-DM-002: the review sent the result back (round 1)
PI-DM-002: attempt 2 with author (llamacpp/qwen4-35b)
PI-DM-002: reviewer 2 with reviewer (llamacpp/qwen4-35b)
PI-DM-002: reviewer verdict `pass` with 0 finding(s)
PI-DM-002: passed; result on branch hobsmith/PI-DM-002 (every gate check passed, and the review passed; merged by the workflow)
PI-DM-002: done (its review branch is merged)
passed     PI-DM-001  hobsmith/PI-DM-001
passed     PI-DM-002  hobsmith/PI-DM-002
```

## This site was made the same way

{% <fact id="F-125 F-134 F-149 F-120 F-146 F-147"> %}
The page you are reading went through a workflow like the one above: a writer, a designer, checks that are programs, and reviews by sessions that did not write it, each of which could send it back. The [repository of this site](https://github.com/Hobsmith/hobsmith.github.io) shows the whole project, driven by Hobsmith; [About](@/about.md#how-this-site-was-made) tells how.
{% </fact> %}

{{ <button href="@/how-it-works.md" text="See how a work item goes through Hobsmith" /> }}
