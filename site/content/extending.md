+++
title = "Connect your own tools to Hobsmith"
description = "Your linter, a script that routes work, the chat where you want to be asked: each joins Hobsmith as a plain command in any language. Three real ones."
weight = 37
[extra]
+++

{% <fact id="F-266 F-267 F-291"> %}
<p class="lede">You have a linter that must pass, a script that knows when a change needs a second judge, a chat where you would rather be asked. Each of them joins Hobsmith as an ordinary command, in any language: it gets a folder and a few variables, and answers with its exit code or one line of JSON. Nothing links against Hobsmith, and you change none of its code.</p>
{% </fact> %}

Below are three that make this site, each as the file it is, and after them every way there is.

## Your test or linter becomes a check

{% <fact id="F-270 F-272 F-273"> %}
This site has a script that reads the finished pages and stops a claim without a source, a link that leads nowhere and a file loaded from elsewhere. It is a script of this office, and no part of Hobsmith. Two entries make it a check that every page has to pass.
{% </fact> %}

<div class="skill-apart">
<div class="part">

```
# hobsmith/components.toml
[check.pages]
run = "python3 hobsmith/checks/pages.py"
```

<div class="remark" data-fact="F-271 F-376">

**`run` is any command line.** It gets the workspace as its folder, and an hour, or as long as its `timeout` says. Exit code 0 is a pass; on a failure the end of its output goes back to the author as the reason.

</div>
</div>
<div class="part">

```
# hobsmith/kinds.toml
[kind.page.workflow.node.gate]
all = ["model-valid", "pages", "known-mistakes"]
on = { pass = "look", fail = "designer" }
```

<div class="remark" data-fact="F-294">

**The gate of the workflow names it.** All three checks must pass before the page goes on; one failure sends it back to the designer.

</div>
</div>
</div>

{% <fact id="F-283 F-372 F-377"> %}
A check runs as you, outside of an agent's sandbox, unless its environment has <code class="keep">confined = true</code>. Then the kernel gives it its workspace and what you name, and none of your other files, keys or network (Linux 6.7 or newer). Unconfined, it can do what you can do on that machine, so commit only commands you would run yourself.
{% </fact> %}

## A script's last line chooses the next step

{% <fact id="F-275 F-277"> %}
A check says pass or fail. A command step can say more, in words of its own. The visual check of this office, `look`, takes pictures of a changed page and has a model look at them. It ends with one of two answers, `pass` or `ugly`, and the workflow sends the page on or back by that word.
{% </fact> %}

<div class="skill-apart">
<div class="part">

```
# hobsmith/checks/look.py, its last line
print(json.dumps({"verdict": "ugly" if problems else "pass", "reason": "\n".join(problems[:12]) or f"{asked} picture(s) looked at, {left} as before"}))
```

<div class="remark" data-fact="F-276">

**The answer is the last line of output**: `{"verdict": "...", "reason": "..."}`. A step that prints none is judged by its exit code. It reads the facts of the walk from the file that `HOBSMITH_EVENT` names.

</div>
</div>
<div class="part">

```
# hobsmith/kinds.toml
[kind.page.workflow.node.look]
command = "look"
on = { pass = "art-director", ugly = "designer", fail = "person" }
limit = { visits = 3, on = "art-director" }
```

<div class="remark" data-fact="F-274">

**`on` gives each word its way.** `pass` goes to the art director, `ugly` back to the designer, and `fail` to a person.

</div>
</div>
</div>

[How it works](@/how-it-works.md#the-workflow-is-a-drawing-you-can-read-and-change) shows the rest of such a workflow.

## A plugin carries the work out of the house

{% <fact id="F-293 F-289 F-290"> %}
Mail, a messenger, an issue tracker, the place where your site lives: what comes in from outside and goes out is a plugin. This site goes online by one, `hobsmith/plugins/site/`: a `plugin.toml` and a Python file that gets one JSON request on its input and gives one JSON answer on its output.
{% </fact> %}

<div class="skill-apart">
<div class="part">

```
# hobsmith/plugins/site/plugin.toml
name = "site"
version = "1"
description = "Puts the site online, with this repository as it is at the same commit"

[action.publish]
description = "Put the pages of a commit online and make the commit public"
run = "python3 site.py"
input = ["commit", "what"]
# A person sees what would go online and allows it. `approval = "none"` would let every merged change go out by itself.
approval = "person"
# What is online already is seen, and not done again.
repeatable = true
timeout = "5m"
```

<div class="remark" data-fact="F-278">

**One action, and a person allows it.** With `approval = "person"` you see what would go online, each time, and allow it or not. The comment above it says what `"none"` would do.

</div>
</div>
<div class="part">

```
[needs]
network = ["github.com:443"]
```

<div class="remark" data-fact="F-279 F-280">

**All that it gets.** It cannot open another port, nor read your files, unless you lift that.

</div>
</div>
<div class="part">

{% raw %}
```
# hobsmith/kinds.toml, the task that runs after a merge
[task.publish.workflow.node.online]
action = "plugin:site/publish"
with = { commit = "{{answer.commit}}", what = "{{answer.text}}" }
on = { failed = "tell" }
```
{% endraw %}

<div class="remark" data-fact="F-289">

**A step of a workflow calls the action** by the plugin's name and the action's, and hands it the fields it asked for.

</div>
</div>
</div>

{% <fact id="F-284 F-285"> %}
The kernel confines a plugin, on Linux 6.7 or newer. It does nothing until somebody has enabled it, and it stops when one of its files changes, until it is enabled again. The port in `needs.network` is enforced, the host is not: a plugin that gets both a secret and the network has to be trusted with that secret.
{% </fact> %}

{% <fact id="F-281 F-282"> %}
To start one of your own, copy an example from [the repository of Hobsmith](https://github.com/Hobsmith/hobsmith): `examples/plugins/folder-mail` is a mailbox made of two folders, 66 lines of Python, to try it without an account; `examples/plugins/telegram` is a chat with a bot, in 84 lines.
{% </fact> %}

## Every way, from the smallest

{% <fact id="F-269 F-268"> %}
Take the first row that does what you want: the higher it stands, the less there is to look after. Only the last row needs a change in Hobsmith's code.
{% </fact> %}

<figure class="ways">
<div data-fact="F-268">

| You want | You write | Where |
|---|---|---|
| agents that know how things are done here | a skill, a template, a shared part ([Configuration](@/skills.md)) | <code>hobsmith/<wbr>skills/</code>, `templates/`, `parts/` |
| another order of work, another judge, another way back | a workflow: steps, and where each verdict leads | `kinds.toml` |
| something checked by a program | a check: any command | `components.toml` |
| a program that decides where the work goes | a command step of a workflow | `kinds.toml` |
| an item that starts only under a condition of yours | an entry script | `entry` in `kinds.toml` |
| work written when something is missing | a gap rule, with a query or a script of yours | `kinds.toml` |
| something done at a time, or after a merge | a task with a schedule | `kinds.toml` |
| to be told | an alarm command | `[notify]` in `local.toml` |
| mail, a messenger, an issue tracker, a calendar | a plugin: events that come in, actions that go out | <code>hobsmith/<wbr>plugins/<wbr>&lt;name&gt;/</code> |
| your own view, statistics, another program that steers | the JSON output and the event stream | `--json`, `events.jsonl` |
| a coding agent that Hobsmith does not know | an adapter, in Rust, in Hobsmith's code | `src/agent.rs` |

</div>
<figcaption>From the topic “Extending Hobsmith” of the manual. Every row but the last is a text file or a command of yours.</figcaption>
</figure>

{% <fact id="F-286 F-288 F-287"> %}
Hobsmith knows six coding agents: OpenCode, Claude Code, Pi, Antigravity, Muse Code and Copilot CLI. If yours prints what one of them prints, a script that starts it is enough. Otherwise it needs an adapter, which is compiled into Hobsmith and not loaded at run time.
{% </fact> %}

{% <fact id="F-292"> %}
What each program gets and must answer, with every variable, is in the manual:
{% </fact> %}

```sh
hobsmith guide extending
```
