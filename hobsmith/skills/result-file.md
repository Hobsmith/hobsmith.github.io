---
name: result-file
description: "How to finish an attempt: the result file and what goes in it"
for:
  kinds: ["*"]
---

## Use when

Always, as the last step.

## Steps

- Write the result file named in your brief, as one JSON object, and nothing else in it.
- `status` is `finished` or `blocked`. A blocked result has a `reason` that says what is missing.
- `summary` says what changed, in a few sentences, for someone who has not seen the work.
- Put a question for another role or for the owner in `questions`; do not guess.
- Do not claim a check passed unless you ran it.

## Check before finishing

- The file parses as JSON.
- Everything you changed is inside the paths you may change.

## Lessons
- (PI-HS-013) When continuing a sent-back attempt, grep the current files for the quoted text before editing: findings can quote pre-fix text that a provisional commit has already mended, and the right move is then to verify with the reviewer's own check command rather than edit again.
- (PI-HS-016) When a review suggests a demonstrative like 'That loop', check what the paragraph just before ends on: if it names another thing of the same kind, name the thing itself instead.
- (PI-HS-020) When a blocking finding quotes a sentence by line number, grep both the source and the built page for it first: the provisional commit may already carry the fix the reviewer asks for, and the right answer is to show that it is gone, not to rewrite.
- (PI-HS-018) When a finding is about a fact's claim, check whether any page still uses that fact; if not, still narrow the fact to its quote, since the next writer may reach for it.
- (PI-HS-019) When a finding says the page claims a timing the script does not keep, list every added delay in the script (here SAME and DRAW) and make the page name each kind, not only the most common one.
- (PI-HS-029) When a finding quotes a sentence about a coming release, grep both the source and a fresh Zola build for its key words (here text.md, complete kind) and check facts.toml for the facts that carried it; the provisional commit may already have cut both.
- (PI-HS-006) When a sent-back finding asks for wording that keeps to the material, also take out your own judgements (for example 'the one we recommend') in the same sentence, since the reviewer will hold those to the source too.
- (PI-HS-033) (PI-HS-033) When a finding asks to cut a phrase the work item itself suggested (here 'or a user account'), the material wins over the item's wording. Check that the provisional commit has already cut it, with a grep of source and fresh build, before editing again.
- (PI-HS-008) (PI-HS-008) Before mending a sent-back comparison with another tool, grep the source and a fresh build for the quoted phrase: the provisional commit may already hold the reviewer's exact wording.
- (PI-HS-008) When a sandbox finding asks to say what runs unconfined by default, grep the source for the agent names from material/state.md (OpenCode, Pi, Antigravity, Muse Code) and check that the facts carrying them have source material/state.md: the provisional commit may already state it.
- (PI-HS-034) When the owner sends a result back only because the other judges have not seen it yet, edit nothing: re-run pages.py and validate, and write the result.
- (PI-HS-009) Evidence entries must be a file path or a model element id; fact ids like F-080 are neither, so cite facts/facts.toml (and the page) and name the fact ids in the note.
- (PI-HS-031) When a merge round names a conflicting file but the workspace is clean and has no markers, check git diff against main and origin/main, and grep the other branches for the fact ids you added; if nothing clashes, change nothing and re-run the checks.
- (PI-HS-035) When a finding says a recommendation is 'not in the material in that form', grep material/brief.md as well as the file the finding names: the owner's own recommendation may stand there, and a fact sourced to brief.md closes the finding.
