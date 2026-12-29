---
title: Autonomy, escalation, bounds and intervention
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-008: Autonomy, escalation, bounds and intervention

Covers D34, D35, D37, D59 and D89 of [concept 2.1](../concept/vision.md).

## Problem

Agents can start each other's work without a person. That is the point of Aidrid, and also its danger: a chain can run
in circles, spend a budget or go in the wrong direction while nobody looks. People need a normal case that runs by
itself, points at which it stops, and a way to step in.

## Decision

By default, runs start on their own, within limits. The change owner can choose a stricter mode, and a team policy can
set a minimum for each discipline. **Escalation points** and **bounds** pause the affected chain and tell a person
why; a used-up budget pauses all new runs of the change. Nothing stops silently. People step in with exact, recorded
actions.

| # | Decision |
| --- | --- |
| D34 | Each change has an autonomy mode chosen by its owner: auto (default), approve or manual; team policy may set a stricter minimum per discipline |
| D35 | Escalation points (baseline plus team additions) pause the affected chain in every mode and send a blocking question or proposal to the responsible human; findings relevant to security go to the holder of sec, or to its stand-in where there is no holder |
| D37 | Bounds: a per-change budget set by the owner, reserved per run before it starts; a cap on agent-triggered chains; a limit on rounds between two disciplines, where going back to the asker is allowed; hitting a bound pauses and notifies the owner |
| D59 | Escalation is evaluated by tooling on structured signals; a run can raise but never lower or suppress an escalation |
| D89 | People intervene by pausing or abandoning a change and by replacing, taking over or withdrawing a request, always as an exact, recorded action. Any team member may pause, only the owner resumes; a deputy, or a role named in the settings, steps in for an absent owner |

## Options turned down

- **Approving every plan by default,** as in SpecOrigin v1. It remains as the mode `approve`. Runs only write drafts,
  and a person signs those anyway.
- **Forbidding every cycle,** as in concept 2.0. This would also stop the way back from a question to its asker, which
  is needed and no longer counts as a cycle. A limit on rounds takes its place.
- **Counting the cost after a run.** The budget would be overspent before anyone notices. It is reserved in advance.
- **Stopping in the middle of a run** when a limit is reached. The dispatcher checks before each run; running ones
  finish. Only a run that has used up its own budget ends early, and it hands in its draft so far.
- **Pausing the whole change at each escalation.** Only the request and what comes from it are affected.
- **Letting a run judge whether to escalate.** Injected text could tell it not to. A run can raise an escalation,
  never lower one.
- **Only the owner may pause.** A pause is urgent, loses no work and can be undone, so any team member may do it.
- **Anyone may resume.** This starts work and spends budget, so it needs the view of the whole change.
- **Stepping in by free text.** "Please stop this" is talk. Only an exact action has an effect.
- **Abandoning a change by itself when nobody works on it.** The owner gets a notice instead.

## Cost

- In `auto`, work and money can go into a wrong direction until the next limit or review.
- A paused chain waits for a person. If the owner is absent, a deputy has to be named or a role has to step in.
- When the budget is used up, no new run of the change starts, not even a conversation, until the owner raises it.
- Any team member can pause a change. A pause does not end by itself: until the owner or whoever steps in resumes it,
  no new run on a request starts and the change cannot close.
- Cancelling a request stops its running runs, and their result does not count.
- Some escalation points depend on what an agent writes, such as the severity of a finding. If it rates one too low,
  the chain goes on, and only the review before the signature can catch it.
- Reserved budgets make a change pause earlier than its real spending would.
- An abandoned change cannot be reopened. A new one starts from its archive, and its drafts are reviewed again.
- The limits (ten requests in a chain, three rounds between two disciplines) are starting values without evidence.

## Related

- [Concept](../concept/vision.md), sections 2.10, 2.11 and 2.15
- [How it works](../concept/how-it-works.md): HUC-06 and SUC-02
- [DDR-006](DDR-006-interactions-and-exchange-between-disciplines.md): what happens while a question waits
