---
title: Dispatcher, providers and configuration
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-007: Dispatcher, providers and configuration

Covers D33, D39, D78, D79 and D98 of [concept 2.1](../concept/vision.md).

## Problem

Something has to decide which agent runs next, and something has to run it. If this part makes judgments or reads
content, injected text can steer it. It also needs settings, and nobody should be able to loosen the rules for their
own work.

## Decision

The Routing Space is a blackboard: records in the medium trigger the **dispatcher**, which follows fixed rules and is
the only one that starts an agent of another discipline. **Agent providers** fetch their runs from it. The settings of
a project are in `.aidrid/`, those of the platform in a separate control repository. Aidrid reads the project settings
from the collecting branch only, so a change cannot loosen its own rules.

| # | Decision |
| --- | --- |
| D33 | The Routing Space is a medium-driven blackboard: interactions addressed to a discipline trigger the dispatcher, its control component, which starts that discipline's run; v1 orchestration applies inside runs, among helpers of the same discipline |
| D39 | The project configuration in `.aidrid/` changes only through a change. Its governance parts (coverage map, review rules, minimum autonomy modes, escalation points, lists of channels, AI services, external systems and security-relevant content) need two human signatures, one in a solo team: one from a person who may merge into the collecting branch, the other from any other person in the coverage map. The other settings need one. Loosening notifies every human; the first version is approved by whoever may merge into the collecting branch |
| D78 | The dispatcher has three parts (request handler, run queue, run handler) and is the only one that starts an agent of another discipline; routing state is separate for each change and opened mechanically; other disciplines start on demand |
| D79 | Agent providers fetch their runs; the provider map says which may run what. Project configuration is in `.aidrid/`, read from the collecting branch only and without secrets; platform configuration is in the control repository. One installation per project for now |
| D98 | A project is connected by a change request that adds `.aidrid/`, approved by whoever may merge into the collecting branch; existing content is scanned and marked `inherited`: valid as an input, trust level internal, never reviewed; what the scan blocks is quarantined |

## Options turned down

- **An orchestrator that plans across disciplines,** as in SpecOrigin v1. It still conducts inside a run, among
  helpers of one discipline. Across disciplines, the records in the medium drive the work.
- **A dispatcher that judges,** for example what is urgent. Injected text could steer it. Judgment belongs to agents
  that only draft and propose, such as the coordinator (DDR-009).
- **A broker** to which providers publish what they can start, and from which the dispatcher picks one. It needs a
  live registry. Fetching does without one.
- **The dispatcher pushes runs to providers.** It would have to know at every moment which provider is alive. When
  providers fetch, a lost one simply stops asking, and another one takes over its run.
- **Settings read from the change branch.** A change could raise its own budget or switch sec to `auto`.
- **Platform settings on a branch of the project repository.** They belong to the platform, not to a project.
- **Two signatures for every setting in `.aidrid/`.** The governance parts keep the two signatures that concept 2.0
  already asked for. The others, such as budgets and waiting times, need one: they change often and do not decide who
  signs.
- **One platform for several projects from the start.** Each project has its own installation for now. The design
  allows a shared one later. The sources record no reason.
- **Existing content counts as external.** Every run on an existing code base would be tainted.

## Cost

- The dispatcher states what a run needs but cannot choose the provider.
- If no provider may run a discipline, its runs wait. The change owner gets a notice only after a while.
- A new setting takes effect only when its change closes.
- Each installation needs a control repository and someone who looks after it.
- In a public project the settings are public too. They may hold only references to secrets.
- When a project is connected, no coverage map exists yet. So the first version of all settings, including who signs
  for what, has only the approval of whoever may merge.
- Content marked `inherited` counts as valid and internal although nobody has reviewed it. A scan can miss injected
  text in new wording (concept section 2.18).

## Related

- [Concept](../concept/vision.md), sections 2.5, 2.11 and 2.12
- [How it works](../concept/how-it-works.md): HUC-01 and SUC-05
- [Implementation notes](../implementation/implementation-notes.md): queue, leases and provider map
- [DDR-008](DDR-008-autonomy-escalation-bounds-and-intervention.md): autonomy modes, budgets and escalation points
- [DDR-010](DDR-010-channels-surfaces-conversations-and-commands.md): conversations, which start on a signal of the
  gateway and not on a record
- [DDR-013](DDR-013-audiences-who-may-see-what.md): a public project can be connected only with a restricted
  repository
