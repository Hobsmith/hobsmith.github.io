<!--
Where it goes: the start page of the GitHub organisation https://github.com/Hobsmith, as profile/README.md in its repository named .github. The owner puts it there, or does not.
What the owner checks first:
- The three repositories named below are public and open, and https://hobsmith.work/getting-started/ and https://hobsmith.work/demo/ open.
- The newest release on https://github.com/Hobsmith/hobsmith/releases is the one the site installs.
- Fill in or cut each [owner: …]. The licence of Syscribe and of the site's repository is not in the material this office has, so this page names only Hobsmith's.
The comments that name facts (in facts/facts.toml) do not show on GitHub and may stay.
-->

# Hobsmith

> Syscribe writes it down. Hobsmith builds it while you sleep.

You write down the work; Hobsmith has coding agents do it, runs your checks and a second review on every result, and merges what passes. It runs on your own Linux machine, with the agent you already use. <!-- F-013 F-004 F-142 F-114 -->

## What is here

- [hobsmith](https://github.com/Hobsmith/hobsmith): the program. It takes work items from a Syscribe model, has agents do them, checks and reviews every result, and merges what passes. Apache License 2.0. Download the newest from its [releases](https://github.com/Hobsmith/hobsmith/releases). <!-- F-013 F-014 F-123 F-141 -->
- [hobsmith.github.io](https://github.com/Hobsmith/hobsmith.github.io): the site at https://hobsmith.work, and a whole project driven by Hobsmith: the roles that made the site, their workflow and the checks, open to read. <!-- F-125 F-064 -->

Hobsmith needs [Syscribe](https://github.com/sjames/syscribe), which lives in its own repository. Syscribe keeps requirements, decisions, tests and work items as plain text files in git and checks how they hang together. It is by the same author and is useful without Hobsmith. <!-- F-012 F-015 -->

## Where to begin

1. [Getting started](https://hobsmith.work/getting-started/): from nothing to a first merged result. Your coding agent can do the setup with you. <!-- F-093 -->
2. [The run](https://hobsmith.work/demo/): one real run, with its log.

Before the first run: after `hobsmith init`, OpenCode, Pi, Antigravity and Muse Code run without a sandbox and can do whatever you can do on that machine. <!-- F-353 -->

Questions and answers are at https://hobsmith.work/faq/. A security problem goes to "Report a vulnerability" on the Security tab of the repository, not to an issue. <!-- F-045 -->

[owner: how you want people to take part, if not as https://hobsmith.work/about/ says.]
