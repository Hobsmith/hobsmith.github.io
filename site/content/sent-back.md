+++
title = "What was sent back"
description = "Work on this site that did not pass: what was made, what the reviewer said in its own words, and what became of it."
weight = 42
[extra]
nav = "Sent back"
+++

{% <fact id="F-240 F-145 F-146 F-147"> %}
Every page of this site went to sessions that had not written it, and each of them could send it back. These are real cases of 23 December 2026: what stood there, the finding in the reviewer's own words, shortened but not changed, and what became of it.
{% </fact> %}

{% <fact id="F-259 F-260 F-126 F-245"> %}
A review does not find everything: in the first case below, the round before had let the number pass. That is why commands check each result first, and the review comes after them.
{% </fact> %}

## Ten tests, not eleven

{% <fact id="F-241 F-242"> %}
The strategy wanted the page on the run to say "all 11 tests pass". The fact-checker did not take the text's word for it: it ran the tests of the demonstration itself, and there were ten.
{% </fact> %}

{% <fact id="F-261"> %}
{{< logline text="23 December, 12:17: facts said revise, after 16 min" back={true} /> }}
{% </fact> %}

{% <fact id="F-243 F-244 F-245"> %}
> Section 4.4 commits the demonstration page to 'all 11 tests pass (F-053)', but the number does not reproduce from the demo's own files. material/demo/test_count.py defines exactly 10 test methods and 'python3 -m unittest discover -s tests' reports 'Ran 10 tests'. … A page that says 'all 11 tests pass' beside a demo folder that runs 10 tests is falsifiable in under a minute … Round 1 verified 'the 11 tests as the README tells them', from the text; running the test file is new evidence.
{% </fact> %}

{% <fact id="F-246 F-052"> %}
It was right: a file with one test had been left out when the material was put together. The file was added, there were eleven, and [the page on the run](@/demo.md) says so. [Read this review in the record of PI-HS-002](https://github.com/Hobsmith/hobsmith.github.io/blob/main/record/PI-HS-002.md).
{% </fact> %}

## A sentence about another tool, with nothing behind it

{% <fact id="F-247"> %}
The strategy said of personal assistants that the work does not get finished with them.
{% </fact> %}

{% <fact id="F-262"> %}
{{< logline text="23 December, 11:49: facts said revise, after 17 min" back={true} /> }}
{% </fact> %}

{% <fact id="F-248 F-249"> %}
> Section 1.1 says of personal assistants: 'the assistant answers, but the work does not get finished (F-087).' The material does not say that. … nowhere does it say an assistant fails to finish the work, and for the many small things it is for it may finish them.
{% </fact> %}

{% <fact id="F-250"> %}
Nothing in the material said so, and the sentence went. [Read this review in the record of PI-HS-002](https://github.com/Hobsmith/hobsmith.github.io/blob/main/record/PI-HS-002.md).
{% </fact> %}

## A letter alone on its line

{% <fact id="F-251"> %}
On a phone, the command to install broke in the middle of a word.
{% </fact> %}

{% <fact id="F-263"> %}
{{< logline text="23 December, 21:53: art-director said revise, after 6 min" back={true} /> }}
{% </fact> %}

{% <fact id="F-252 F-253"> %}
> On the phone pictures (390 px, light and dark) the second install command breaks mid-word: the line ends <code>https://github.com/<wbr>Hobsmith/<wbr>hobsmit</code> and the next line begins with a lone `h` before `hobsmith` (<code class="keep">h hobsmith</code>). … A visitor on the phone … sees a corrupted command; the stray character is what a visitor notices.
{% </fact> %}

{% <fact id="F-254"> %}
The art director saw it in the picture of the page. The designer let the commands scroll sideways. [Read this review in the record of PI-HS-014](https://github.com/Hobsmith/hobsmith.github.io/blob/main/record/PI-HS-014.md).
{% </fact> %}

## Two lines that belong to nothing

{% <fact id="F-258"> %}
The figure on [How it works](@/how-it-works.md) draws the path of one work item. Under the drawing stood two sentences.
{% </fact> %}

<figure class="sent-back-shot">
<img src="/img/sent-back-figure-before.png" alt="The figure as it was sent back: four points on one line, named author, gate, review and merged, and a red arc from review back to author marked 'sent back — tried again'. Below the drawing, apart from it, two lines of text: '3 reviews, then an arbiter decides' and 'you are asked when the rules say so'." width="640" height="372">
<figcaption>As it was sent back: the two last lines stand in empty space below the drawing.</figcaption>
</figure>

{% <fact id="F-264"> %}
{{< logline text="23 December, 23:21: art-director said revise, after 6 min" back={true} /> }}
{% </fact> %}

{% <fact id="F-255 F-256"> %}
> The figure's two last lines — "3 reviews, then an arbiter decides" and "you are asked when the rules say so" — float in empty space below the drawing with nothing to point at: no node, no branch, no line. … The figure explains one thing; these lines try to make it explain three without drawing them.
{% </fact> %}

{% <fact id="F-257"> %}
The designer's next two drawings failed the look of the page as well. Then the item got a sketch, made outside this office, and the designer drew the figure from it.
{% </fact> %}

<figure class="sent-back-shot">
<img src="/img/sent-back-figure-after.png" alt="The figure as it was merged: the same four points on one line and the red arc marked 'sent back'. Two short lines now hang down from the line to hollow points: under author, 'you, when it asks'; under review, 'an arbiter, after 3 rounds'." width="640" height="352">
<figcaption>As it was merged: the person and the arbiter are points on the drawing, each at the step it belongs to.</figcaption>
</figure>

{% <fact id="F-265"> %}
[Read this review in the record of PI-HS-005](https://github.com/Hobsmith/hobsmith.github.io/blob/main/record/PI-HS-005.md), or [the record of every work item](https://github.com/Hobsmith/hobsmith.github.io/tree/main/record) of this site.
{% </fact> %}
