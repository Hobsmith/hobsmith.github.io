# The graph, and a program that reads it

The owner, 24 December 2026: "I want to explain how syscribe helps us build a graph as done in several other tools and research papers and how we can use a deterministic tool to process the graph. This syscribe model becomes the guidelines, path, handoff mechanism and also becomes the traceability solution for regulated work like automotive."

`material/syscribe.md` has the features and a case of our own; this has the idea and its neighbours.

## Others give agents a graph, too

Read on 24 December 2026, at the source. Each is named for what it says of itself; none is run down, and none is said to be worse.

- **GraphRAG** (Edge and others, Microsoft Research, 2024, https://arxiv.org/abs/2404.16130): "Our approach uses an LLM to build a graph index in two stages: first, to derive an entity knowledge graph from the source documents, then to pregenerate community summaries".
- **CodexGraph** (Liu and others, 2024, https://arxiv.org/abs/2408.03910): "a system that integrates LLM agents with graph database interfaces extracted from code repositories".
- **RepoGraph** (Ouyang and others, 2024, https://arxiv.org/abs/2410.14684): "a plug-in module that manages a repository-level structure for modern AI software engineering solutions"; plugged into four methods, it "substantially boosts the performance of all systems".
- **LocAgent** (Chen and others, 2025, https://arxiv.org/abs/2503.09089): "By parsing codebases into directed heterogeneous graphs", it lets agents find where a change has to be made.
- **Beads** (https://github.com/steveyegge/beads): "Distributed graph issue tracker for AI agents". "It replaces messy markdown plans with a dependency-aware graph, allowing agents to handle long-horizon tasks without losing context."
- On cars: **Cheng and others, 2026** (https://arxiv.org/abs/2602.19614), "Workflow-Level Design Principles for Trustworthy GenAI in Automotive System Engineering": "we propagate requirement deltas into SysML v2 models and validate updates via compilation and static analysis".
- On traces: **ReqToCode**, Schlathoelter, 2026 (https://arxiv.org/abs/2603.13999): "traces degrade silently as requirements, code, and tests evolve independently across tools, repositories, and revisions".

**What they share:** an agent does better with the structure of a thing than with a heap of its text.

**What is different here.** The graphs of GraphRAG, CodexGraph and LocAgent are derived: from texts, by a model, or from code, by a parser. They say what is there. The graph of a Syscribe model is written, by people and agents, and is the source itself: it says what is wanted, why it was decided so, what is to be done and what proves it. Code alone cannot say that. Beads is written too; it holds the work, and a Syscribe model holds the
requirements, decisions, architecture and tests beside it.

## A program reads it, and no model

What follows from the graph is computed. The same question gets the same answer, it costs no tokens, and it takes milliseconds. Of Hobsmith's own model, on 24 December 2026: 270 elements, among them 41 requirements, 51 decisions, 41 test cases and 108 work items. Measured on a desktop computer: to check all of it 0.16 seconds; to say what depends on one requirement 0.015 seconds.
Later that day, when it had caught up with the program: 308 elements, among them 54 requirements, 51 decisions, 56 test cases, 108 work items and 29 parts of the architecture; the times were the same.

| Asked | Command |
|---|---|
| What may I do next, and why not the rest? | `syscribe next` |
| What do I need to know for this item? | `syscribe context PI-…` |
| What depends on this requirement? | `syscribe impact REQ-…` |
| Does everything still hold together? | `syscribe validate` |
| Is every requirement verified? | `syscribe matrix` |
| What is due again? | `syscribe due` |

A real answer, word for word, to `syscribe impact REQ-SMT-003` ("A result shall pass only on checks that its author cannot influence") in Hobsmith's own model:

```
REQ-SMT-003 [Requirement, approved]
├── REQ-SMT-013 [Requirement, review] via derivedChildren
│   ├── Architecture::DiffInspector [PartDef] via satisfiedBy
│   │   └── Architecture::HobsmithSystem [PartDef] via typedUsages
│   │       └── Architecture::hobsmith [Part] via typedUsages
│   └── TC-SMT-013 [TestCase, review] via verifiedBy
├── REQ-SMT-014 [Requirement, review] via derivedChildren
│   ├── Architecture::WorkspaceProvider [PartDef] via satisfiedBy
│   └── TC-SMT-014 [TestCase, review] via verifiedBy
├── REQ-SMT-015 [Requirement, review] via derivedChildren
│   ├── Architecture::Sandbox [PartDef] via satisfiedBy
│   └── TC-SMT-015 [TestCase, review] via verifiedBy
├── REQ-SMT-016 [Requirement, review] via derivedChildren
│   ├── Architecture::CheckRunner [PartDef] via satisfiedBy
│   └── TC-SMT-016 [TestCase, review] via verifiedBy
├── REQ-SMT-017 [Requirement, review] via derivedChildren
│   └── TC-SMT-017 [TestCase, review] via verifiedBy
├── REQ-SMT-018 [Requirement, review] via derivedChildren
│   ├── Architecture::TaskKindRegistry [PartDef] via satisfiedBy
│   └── TC-SMT-018 [TestCase, review] via verifiedBy
└── TC-SMT-003 [TestCase, review] via verifiedBy

20 element(s) reachable
```

The model writes and judges; the program finds the way and keeps the books. That is the division of work: what can be computed is not left to a model.

## Four things that one graph is

1. **The guidelines.** Requirements and accepted decisions say what must hold. An agent gets those that belong to its item, and not a wall of rules.
2. **The path.** Items name what they wait for and how pressing they are. From that the program computes what comes next.
3. **The handoff.** A session ends, another begins, perhaps of another model. What was found, decided and left open stands in the graph, and the next one starts from there. Nothing is handed on by word of mouth.
4. **The trace.** From a requirement to the decision, the design, the test, the work and the commit that did it, and back.

## Regulated work, such as cars

There the trace is asked for: from requirement to test and back, kept up to date. It is usually made afterwards, by hand. Here it comes about with the work, as the work goes along the graph: an item names its requirement, a result its evidence, a review its findings, and each is a commit.

- Syscribe checks links, levels of integrity and coverage, and ships a demonstration of an engine control unit after ISO 26262 (https://github.com/sjames/syscribe, `model_auto/`).
- Syscribe has a qualification package of its own, written in its own format, and says that it targets tool confidence level TCL2 of ISO 26262 (https://sjames.github.io/syscribe).

**Never say:** that Hobsmith or a product made with it is certified, qualified, compliant or safe; that a trace proves that the software is right. A trace shows what was asked, what was done and what was checked. Whether that is enough is judged by people. Hobsmith itself has no qualification.

**Be honest about our own model.** In the morning of 24 December 2026 this stood here: it has 41 requirements, of which the owner has approved 8, and its test cases are not linked with the real tests yet. Since then: it has 54 requirements, of which the owner has approved 21; the 13 newest are linked with the tests that run at every change. The rest is still to be reviewed.
