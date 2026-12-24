# Extending Hobsmith

The owner, 24 December 2026: "We also need to document the extension mechanisms of hobsmith". The reference is the topic `extending` of the manual (`hobsmith guide extending`; here as `material/extending-manual.md`). The page tells it to somebody who asks: "Can I make it do what we need?"

**The thought.** Hobsmith is the loop and little else. What a product needs is put in from outside, as text files and as ordinary commands in any language. Nobody has to change Hobsmith's code, or learn an interface of its own: a program gets a folder and a few variables, and answers with its exit code or one line of JSON.

## Three examples that exist

**1. A check: any command.** From `hobsmith/components.toml` of this site: `pages` runs `python3 hobsmith/checks/pages.py`, which reads the finished pages and stops a claim without a source, a link that leads nowhere and a file loaded from elsewhere. It is a script of this office, and no part of Hobsmith.

**2. A step that decides.** The visual check of this office, `look`, is a script too. It takes pictures of a changed page, has a model look at them, and answers on its last line: `{"verdict": "pass", "reason": "..."}` or `{"verdict": "ugly", "reason": "..."}`. The workflow in `hobsmith/kinds.toml` says where each answer leads: `pass` to the art director, `ugly` back to the designer. The words are the script's own.

**3. A plugin.** This site goes online by one: `hobsmith/plugins/site/`, a `plugin.toml` and a Python file. It offers one action, `publish`, with `approval = "person"`: each time a person sees what would go out and allows it. Its `plugin.toml` asks for one thing, `network = ["github.com:443"]`; a program in it cannot open another port, nor read your files, unless you lift that. In the repository of Hobsmith there are two more to copy: `examples/plugins/folder-mail`, a mailbox made of two folders to try it without an account (66 lines of Python), and `examples/plugins/telegram`, a chat with a bot (84 lines).

## What there is, from the smallest on

Skills and templates (the page Configuration has them) · workflows · checks · steps that decide · conditions for an item to start · rules that find missing work · tasks at a time or after a merge · an alarm command · plugins, for what comes in from outside and goes out · JSON output and a stream of events, for a program or a view of your own · and an adapter in Rust for a coding agent that Hobsmith does not know. It knows six: OpenCode, Claude Code, Pi, Antigravity, Muse Code and Copilot CLI.

## What a reader has to know to be safe

Checks and scripts run as you, outside of an agent's sandbox. A plugin is confined by the kernel (Linux 6.7 or newer), does nothing before somebody has enabled it, and stops when one of its files changes, until it is enabled again. The port is enforced and the host is not: a plugin that gets both a secret and the network has to be trusted with the secret.

**Do not claim** that there is a shop or a collection of plugins, nor that adapters can be loaded at run time: they are part of the code.
