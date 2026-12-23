# Why Syscribe carries this

Syscribe 0.67.1, https://github.com/sjames/syscribe. What is said here was tried or stands in its release notes of 24 December 2026.

An agent begins every session with nothing. What was decided, why, what must hold and what is still open has to stand somewhere, in a form that the next session can read and that a program can check. That is what Syscribe is for.

- **It is text in the repository.** Requirements, decisions, architecture, tests and work items are Markdown files with a few fields at the top. A change to them is a commit, with its author and its date, and is reviewed like code.
- **They hang together, and a program checks that.** A work item names the requirement that it serves, and its result names the evidence. `syscribe validate` finds a link that leads nowhere.
- **An agent cannot break it unseen.** Through Syscribe's server a write is first tried: it says which errors the change would bring, and a change that would leave a link leading nowhere is refused.
- **An item says what counts as done, before the work starts.** It has acceptance criteria, and each needs its evidence. An item that is set to done with a criterion unmet is an error, and an agent's change that takes a criterion away or rewords it is refused. New in 0.67.0.
- **What is most pressing comes first.** Items have a priority, and what blocks a pressing item becomes pressing too. New in 0.67.0.
- **An item can wait for an answer.** `blockedBy: PI-X#Q1` waits on an open question, and only a person answers those that are meant for a person. New in 0.67.0.
- **Work can come back.** `recurs: monthly` on an item: "look for newer versions of what we depend on". Syscribe says when it is due, Hobsmith does it on the day, notes the date and the commit, and leaves the item open for the next time. New in Syscribe 0.67.0 and Hobsmith 0.1.0.
- **A project can have its own kinds of things.** A few lines in `.syscribe.toml` declare a type, with fields that are checked. Tried with a type "Post" whose channel may be reddit, x or hn: a post for facebook was refused with "custom_fields.channel = facebook on 'POST-TR-001' is not one of reddit, x, hn". New in 0.67.0.

**A case of our own, of 24 December 2026.** Before Hobsmith 0.1.0 went out, its branch was brought up to date, and with that a commit got another number. The finished item PI-SMT-103 still named the old one as its proof. The build and all tests passed. Syscribe stopped it: "PlanningItem evidence `commit` '0ffb44008cee' is unknown". Nobody had looked for that. The run is public:
https://github.com/Hobsmith/hobsmith/actions/runs/51453663228

**How the two go together.** Syscribe holds what is wanted, what was decided and what is proven. Hobsmith asks it what comes next, gives that to an agent with what belongs to it, checks the result, and writes the outcome back. So the hundredth session knows as much as the first, and a different agent can go on where one stopped.

Do not claim: that it finds wrong requirements, or that a model of this kind costs nothing to keep. It has to be written, and small projects do well without it.
