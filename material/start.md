# From nothing to the first merged result

Walked through on 23 December 2026 in a clean Ubuntu 24.04, as a user who had nothing, with the README of
https://github.com/Hobsmith/hobsmith as it is there now (`material/readme.md` is a copy without its section on the history). The agent of the walk was a script and no model, so
its times say nothing of a model's.

**Since 24 December 2026, with Hobsmith 0.1.0 and Syscribe 0.67.1:** in the same clean Ubuntu, the README's commands had both programs there in ten seconds. Needed before are git and curl, and an agent that is set up with a model; no Rust and no compiler. What is said below of building is the second way.

- Needed before: git, a current Rust (https://rustup.rs) with a C compiler (`sudo apt install build-essential`), and an agent that is set up with a model.
- Syscribe took 4 minutes and 50 seconds to build and Hobsmith 42 seconds, on six cores of a desktop computer.
- After `hobsmith init`, `hobsmith check` names what is missing: the models of the profiles `author` and `reviewer`; the agent's program, if it is not
  installed; the sandbox, if it does not work on this machine. It ends with "configuration ok" when one can go on.
- The sandbox does not work on a standard Ubuntu. The two ways out: an AppArmor profile that grants `userns` to /usr/bin/bwrap, or `sandbox = "none"`,
  with which the agents can do whatever the person can do on that machine.
- A repository without a commit is refused by `hobsmith drive`: agents begin from a commit.
- A work item without a parent needs `achieves`, a requirement that it serves. The README has both files, ready to copy.
- What one sees at the end: "PI-DM-001: passed; result on branch hobsmith/PI-DM-001 (every gate check passed, and the review passed; merged by the
  workflow)", and `git log` shows "Merge hobsmith/PI-DM-001 (Hobsmith, by the workflow)".
- Until 0.1.0 two projects of the same name shared their saved state; since 0.2.0 Hobsmith keeps them apart and says so.
