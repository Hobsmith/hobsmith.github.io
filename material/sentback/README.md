# What was sent back while this site was made

Four real cases of 23 December 2026. Author and reviewer were sessions of their own; the reviewer had not written what it judged. The findings stand here word for word; every review is in `record/`.

## 1. Ten tests, not eleven

The strategy wanted a page to say "all 11 tests pass". The fact checker did not believe the text: it ran the tests of the demonstration itself, and there were ten. It sent the result back and asked whether a test was missing. It was right: a file with one test had been left out when the material was put together. The file was added, and there were eleven.
Item PI-HS-002, 2026-12-23 06:47:47 UTC:

> Section 4.4 commits the demonstration page to 'all 11 tests pass (F-053)', but the number does not reproduce from the demo's own files. material/demo/test_count.py defines exactly 10 test methods and 'python3 -m unittest discover -s tests' reports 'Ran 10 tests'. The materials' own account says the project held 9 tests when PI-DM-001 merged (results.txt: 'Ran python3 -m unittest discover -s tests (9 tests OK)'; reviewer: 'All 9 tests pass (ran unittest discover myself)') and that PI-DM-002 added two ('Add two small unittest cases'), giving 11 - stated in results.txt three times ('all 11 tests pass' twice, 'Verified independently on the checkout (11 tests pass)') and in material/README.md ('All 11 tests of the project pass (one of them stood there before)'). But the bundled final test file holds 10, and 8 before PI-DM-002's two, not 9. So either a test is missing from material/demo/, which contradicts README.md's 'nothing changed but private paths and the name of a person' (F-047), or the count in README.md and the three reviews is wrong.
> 
> Because: The demonstration page's one job is to answer 'Did this really happen?' with what a reader can check, and its numbers must hold against the files the page shows. A page that says 'all 11 tests pass' beside a demo folder that runs 10 tests is falsifiable in under a minute, and the brief allows only what is so: 'Everything we claim is so and has its fact' and 'Never invent a user, a quotation, a number or an output'. The register entries are formally sound - F-052 (facts/facts.toml:333) and F-053 (facts/facts.toml:339) quote material/demo/results.txt and material/README.md word for word and their claims say no more - but the strategy must not commit the number to the page while the demo's own artifact contradicts it. Round 1 verified 'the 11 tests as the README tells them', from the text; running the test file is new evidence.

## 2. A sentence about somebody else

The strategy said of personal assistants that the work does not get finished with them. The fact checker found nothing in the material that says so, and the sentence went. Item PI-HS-002, 2026-12-23 06:19:20 UTC:

> Section 1.1 says of personal assistants: 'the assistant answers, but the work does not get finished (F-087).' The material does not say that. It says an assistant is 'an assistant you talk to, for many small things' and that 'one can use both' (the F-087 quote); nowhere does it say an assistant fails to finish the work, and for the many small things it is for it may finish them.
> 
> Because: A statement about another tool with no source in material/ goes; the brief also says 'Do not run down other tools, and do not claim to be better than one', and 'one can use both' sits against the sentence. A later page that repeats it would publish an unsupported claim about OpenClaw.

## 3. A letter alone on its line

On a phone the command to install broke in the middle of a word. The art director saw it in the picture of the page; the designer let the commands scroll sideways. Item PI-HS-014, 2026-12-23 16:23:43 UTC:

> On the phone pictures (390 px, light and dark) the second install command breaks mid-word: the line ends `https://github.com/Hobsmith/hobsmit` and the next line begins with a lone `h` before `hobsmith` (`h hobsmith`). The URL reads as broken and a one-character orphan line reads as a typo, in the one block this attempt added and the owner asked to stand alone in a copyable block.
> 
> Because: The commands are longer than the phone's code column, and `pre{white-space:pre-wrap;overflow-wrap:break-word}` splits the 36-character URL; the desktop wraps at spaces and is fine, and the first command wraps cleanly on the phone too, so only the install block shows this. A visitor on the phone, judging the program by its pages under the owner's quality bar, sees a corrupted command; the stray character is what a visitor notices.

## 4. Two lines that belong to nothing

Pictures: `figure-before.png` as it was sent back, `figure-after.png` as it was merged. The designer's next two drawings failed the look of the page as well; then the item got a sketch, made outside this office, and the designer drew the figure from it. Whoever tells this case tells that too. Item PI-HS-005, 2026-12-23 17:51:35 UTC:

> The figure's two last lines — "3 reviews, then an arbiter decides" and "you are asked when the rules say so" — float in empty space below the drawing with nothing to point at: no node, no branch, no line. The drawing itself shows only the path and its send-back arc; these two sentences are a legend for parts of the workflow the drawing never draws, and the figure's own <title> promises "a question with no answer in the graph is asked of you" that the graph does not contain.
> 
> Because: design/system.md: "labels sit directly on the drawing, no legend, each word exactly over the point it names". A1 requires the drawing to show how often an item may be tried again and when a person is asked; as drawn, only two orphaned sentences in space say it, and a visitor meets them under an otherwise finished figure asking "arbiter? where? asked? by what?". The figure explains one thing; these lines try to make it explain three without drawing them.
