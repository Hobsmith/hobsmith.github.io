+++
title = "The run"
description = "A real run of the demonstration, with its log: what was done, what was sent back, and what was merged."
weight = 40
[extra]
nav = "The run"
+++

The demonstration is a real run, with nothing changed but private paths and the name of a person. One person wrote the requirement and the first work item; everything after that was done without them, by one local model on a desktop computer. From the first line to the last, the run took {{< fact id="F-049" text="563 seconds" /> }} and ended with two merged results.

The first work item was sent back once, as something was missing: {{< fact id="F-056" text="attempt 5 of the first work item was sent back, as something was missing" /> }} — five of its tests were neither files in the result nor elements of the model. The second work item was made by the workflow, of a remark the review of the first one had left open; {{< fact id="F-050" text="no person wrote it; its first result was sent back by the review, and the second was merged" /> }}.

The second work item shows the send-back:

{{< logline text="PI-DM-002: attempt 1 with author (llamacpp/qwen4-35b)" /> }}
{{< logline text="PI-DM-002: reviewer 1 with reviewer (llamacpp/qwen4-35b)" /> }}
{{< logline text="PI-DM-002: reviewer verdict `revise` with 1 finding(s)" /> }}
{{< logline text="PI-DM-002: the review sent the result back (round 1)" back={true} /> }}
{{< logline text="PI-DM-002: attempt 2 with author (llamacpp/qwen4-35b)" /> }}
{{< logline text="PI-DM-002: reviewer 2 with reviewer (llamacpp/qwen4-35b)" /> }}
{{< logline text="PI-DM-002: reviewer verdict `pass` with 0 finding(s)" /> }}
{{< logline text="PI-DM-002: passed; result on branch hobsmith/PI-DM-002" /> }}

{{< fact id="F-051" text="The tests of the first result asserted only exit code 1, non-empty stderr and empty stdout, and a Python traceback satisfies all three" /> }}. The review said so, and sent the result back; the second attempt fixed the tests. {{< fact id="F-052" text="The final review verified independently on the checkout (11 tests pass) and by mutation on a copy that deleting a branch of the author's code fails the matching test, and the restored copy is green again" /> }}.

{{< fact id="F-054" text="The failed starts are in the history too: the sandbox did not work on this Ubuntu, and then a test had hidden the settings of the agent, so that it did not know the model" /> }}. A run that shows its failures is worth more than one that shows only its wins.

{{< button href="@/how-it-works.md" text="How it works" /> }}
