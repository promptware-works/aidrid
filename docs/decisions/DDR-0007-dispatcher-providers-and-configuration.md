---
title: Dispatcher, providers and configuration
status: Proposed
created: 2026-12-29
accepted:
supersedes:
superseded_by:
---

# DDR-0007: Dispatcher, providers and configuration

Covers D33, D39, D78, D79 and D98 of [concept 2.1](../concept/vision.md).

## Problem

Something has to decide which agent runs next, and something has to run it. If this part makes judgments or reads
content, injected text can steer it. It also needs settings, and nobody should be able to loosen the rules for their
own work.

## Decision

The Routing Space is a blackboard: records in the medium trigger the **dispatcher**, which follows fixed rules and is
the only one that starts an agent of another discipline. **Agent providers** fetch their runs from it. The settings of
a project are in `.aidrid/`, those of the platform in a separate control repository.

| # | Decision |
| --- | --- |
| D33 | The Routing Space is a medium-driven blackboard: interactions addressed to a discipline trigger the dispatcher, its control component, which starts that discipline's run; v1 orchestration applies inside runs, among helpers of the same discipline |
| D39 | The project configuration in `.aidrid/` changes only through a change. Its governance parts (coverage map, review rules, minimum autonomy modes, escalation points, lists of channels, AI services and external systems) need two human signatures, one in a solo team; the other settings need one. Loosening notifies every human; the first version is approved by whoever may merge into the collecting branch |
| D78 | The dispatcher has three parts (request handler, run queue, run handler) and is the only one that starts an agent of another discipline; routing state is separate for each change and opened mechanically; other disciplines start on demand |
| D79 | Agent providers fetch their runs; the provider map says which may run what. Project configuration is in `.aidrid/`, read from the collecting branch only and without secrets; platform configuration is in the control repository. One installation per project for now |
| D98 | A project is connected by a change request that adds `.aidrid/`, approved by whoever may merge into the collecting branch; existing content is marked `inherited`: valid as an input, never reviewed |

## Options turned down

- **An orchestrator that plans across disciplines,** as in SpecOrigin v1. It still conducts inside a run, among
  helpers of one discipline. Across disciplines, the records in the medium drive the work.
- **A dispatcher that judges,** for example what is urgent. Injected text could steer it. Judgment belongs to agents
  that only draft and propose, such as the coordinator (DDR-0009).
- **A broker** to which providers publish what they can start, and from which the dispatcher picks one. It needs a
  live registry. Fetching does without one.
- **The dispatcher pushes runs to providers.** When they fetch, a lost provider loses no work, because another one
  takes over.
- **Settings read from the change branch.** A change could raise its own budget or switch sec to `auto`.
- **Platform settings on a branch of the project repository.** They belong to the platform, not to a project.
- **Two signatures for every setting,** as concept 2.0 demanded for all governance files. Only the governance parts
  need them now; budgets and waiting times need one.
- **One platform for several projects from the start.** Each project has its own installation for now. The design
  allows a shared one later.

## Cost

- The dispatcher states what a run needs but cannot choose the provider.
- If no provider may run a discipline, its runs wait. The change owner gets a notice only after a while.
- A new setting takes effect only when its change closes.
- Each installation needs a control repository and someone who looks after it.
- In a public project the settings are public too. They may hold only references to secrets.
- When a project is connected, no coverage map exists yet. So the first version is approved by whoever may merge.
- Content marked `inherited` counts as valid although nobody has reviewed it.

## Related

- [Concept](../concept/vision.md), sections 2.11 and 2.12
- [How it works](../concept/how-it-works.md): HUC-01 and SUC-05
- [Implementation notes](../implementation/implementation-notes.md): queue, leases and provider map
