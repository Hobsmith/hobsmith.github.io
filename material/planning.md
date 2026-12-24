# Where the work items come from

The owner, 24 December 2026: "About the graph, we should also write about how planning items get created". The rules in full are in `material/manual.md` (topics `files`, `workflows` and `operating`); this says what matters, with what really happened in this project.

**The thought.** A work item is a file of the graph like the others: it names the goal that it belongs to (`parent`), the requirement that it serves (`achieves`) and the items that it waits for (`blockedBy`). So the graph is not only what the work goes along; much of the work comes out of the graph. A person writes the goal, and need not write the list.

## The ways an item comes about

| What makes it | When | An agent has a part in it |
|---|---|---|
| **You** write a file, or have it written | whenever you like | no |
| **The planner** breaks a goal into items | when a goal has no open item left | yes: it proposes, another judges |
| **A gap rule** asks the graph what is missing: a requirement without a test case, a test case that no code names | when a goal has no open item left, before its planner; or after every so many finished items | no: a query finds it, and Hobsmith writes the item |
| **A scout** looks for what no query sees, such as a decision that was carried out by half | after every so many finished items | yes: it proposes, like a planner |
| **A review** that passed and left small remarks open | when the result is merged | no: Hobsmith makes one item of the remarks |
| **An item that is too large** is split into smaller ones | when it fails again and again | yes: a judge decides it |
| **A test that fails, a message, a time of the month** | when it happens, if the project has a task or a schedule for it | as the project says |

## A plan is checked before anything starts

A proposal is a list, and a program looks at it first. It refuses an item without a list of what can be seen to hold when it is done, one whose kind of work does not exist, one that needs a file which is not there and which no other item makes, and a circle in which each waits for the next. Then another agent judges the plan against the goal. Then it is approved, by you or by the workflow, as the project says. Only then are the files written, and the first items start.

## What happened here

This site began as one goal, `PI-HS-001`, written by a person. On 23 December 2026 the planner made a plan of it. All of this is from the log of that day:

- 10:22: the first proposal. 10:25: the review sends it back.
- 10:41: the review sends the second one back.
- 10:53: Hobsmith itself refuses the third. Its words: "item `b` needs `strategy/strategy.md`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`".
- 10:59: the fourth goes back as well, and the planner is at its limit: a person is told. The goal is made clearer.
- 11:03: a new proposal. 11:08: it passes, and is approved.

Eight work items were in it, `PI-HS-002` to `PI-HS-009`, from the strategy to the page "About". No page was begun before.

Two more were written by no person either: `PI-HS-016` and `PI-HS-022` hold what the reviews of `PI-HS-015` and `PI-HS-017` had left open. All of them are in [the model of this site](https://github.com/Hobsmith/hobsmith.github.io/tree/main/model/Plan).

**Do not claim** that a person has nothing to do with the plan: the goal is theirs, and so is the last word if they want it. And the times are those of India; say "in the morning" or leave them out.
