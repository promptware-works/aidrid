---
title: Owning and steering a change
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-008: Owning and steering a change

Covers D12, D26, D32, D34, D35, D37, D59, D88 and D89 of [concept 2.1](../concept/vision.md).

## Problem

Agents can start each other's work without a person. That is the point of Aidrid, and also its danger: a chain can run
in circles, spend a budget or go in the wrong direction while nobody looks. People need a normal case that runs by
itself, points at which it stops, and a way to step in. And for each change it must be clear who opens it, who answers
for it and who closes it.

## Decision

A change has exactly one human **owner**: who opened it, or who confirmed the proposal of an agent. It is always a
person who opens a change and a person who closes it, and it closes only when the **close gate** is met.

By default, runs start on their own, within limits. The change owner can choose a stricter mode, and a team policy can
set a minimum for each discipline. **Escalation points** and **bounds** pause the affected chain and tell a person
why; a used-up budget pauses all new runs of the change. Nothing stops silently. People step in with exact, recorded
actions. Most questions do not block. While one that does waits, a reminder follows, then the stand-in, then the owner.

Where a decision says "by default", the customer may change it within the limit that it names (DDR-016).

| # | Decision |
| --- | --- |
| D12 | By default any human role can open a change, also by marking a ticket; the customer may restrict who, but it is always a person; AI agents can propose one for a human to confirm |
| D26 | Current truth updates all at once when the change closes; by default its owner closes it; the customer may name another role, whose stand-in closes when it is absent, but it is always a person, and only after the close gate (all accepted, none stale, all findings dispositioned, not paused, changes that must close first are closed) — gate extended by D29 |
| D32 | A change has exactly one human owner: its opener (or the confirmer of an AI proposal); ownership is transferable, recorded as a decision; a deputy steps in for absences (D89) |
| D34 | Each change has an autonomy mode chosen by its owner: auto (default), approve or manual; team policy may set a stricter minimum per discipline |
| D35 | Escalation points (baseline plus team additions) pause the affected chain in every mode and send a blocking question or proposal to the responsible human; findings relevant to security go to the holder of sec, or to its stand-in where there is no holder |
| D37 | Bounds: a per-change budget set by the owner, reserved per run before it starts; a cap on agent-triggered chains; a limit on rounds between two disciplines, where going back to the asker is allowed; hitting a bound pauses and notifies the owner |
| D59 | Escalation is evaluated by tooling on structured signals; a run can raise but never lower or suppress an escalation |
| D88 | A question blocks only at an escalation point or when a wrong assumption would waste the work that follows; otherwise the run goes on with a stated assumption. While a blocking question waits: reminder, stand-in, change owner. Silence is never an answer |
| D89 | People intervene by pausing or abandoning a change and by replacing, taking over or withdrawing a request, always as an exact, recorded action. By default any team member may pause; the customer may restrict who, but the owner always can. Only the owner resumes; a deputy, or a role named in the settings, steps in for an absent owner |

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
- **Only the owner may pause,** as the default. A pause is urgent, loses no work and can be undone, so any team member
  may do it unless the customer decides otherwise.
- **Anyone may resume.** This starts work and spends budget, so it needs the view of the whole change.
- **Stepping in by free text.** "Please stop this" is talk. Only an exact action has an effect.
- **Abandoning a change by itself when nobody works on it.** The owner gets a notice instead.
- **A second confirmation after a person has marked a ticket.** Whoever may open a change may do it
  with a mark.
- **Every question blocks.** A person's attention is scarce, and most work can go on.
- **A deadline that turns silence into a yes or a no.** Silence is never an answer.
- **The change owner answers for every discipline.** They may reassign or withdraw a question, but not answer for a
  discipline that they neither hold nor stand in for.

## Cost

- In `auto`, work and money can go into a wrong direction until the next limit or review.
- A paused chain waits for a person. If the owner is absent, a deputy has to be named or a role has to step in.
- When the budget is used up, no new run of the change starts, not even a conversation, until the owner raises it.
- By default any team member can pause a change. A pause does not end by itself: until the owner or whoever steps in
  resumes it, no new run on a request starts and the change cannot close.
- Cancelling a request stops its running runs, and their result does not count.
- Some escalation points depend on what an agent writes, such as the severity of a finding. If it rates one too low,
  the chain goes on, and only the review before the signature can catch it.
- Reserved budgets make a change pause earlier than its real spending would.
- An abandoned change cannot be reopened. A new one starts from its archive, and its drafts are reviewed again.
- One open question, request or proposal is enough to keep a change open.
- A question that nobody answers has the same effect, even if it does not block the work.
- Work done on a wrong assumption has to be done again.
- If the customer names another role than the owner to close, and neither its holder nor its stand-in is there, the
  change waits.

## Related

- [Concept](../concept/vision.md), sections 2.5, 2.9, 2.10, 2.11 and 2.15
- [How it works](../concept/how-it-works.md): HUC-02, HUC-04, HUC-06, HUC-07 and SUC-02
- [DDR-006](DDR-006-interactions-and-exchange-between-disciplines.md): the kinds of interaction that a change has to
  settle before it closes (D29)
- [DDR-005](DDR-005-closing-and-concurrent-changes.md): how a change reaches current truth
- [DDR-016](DDR-016-what-the-customer-decides.md): the defaults, such as budget, limits and waiting times

## Amendments

- **2026-12-30, D26:** if the settings name a role to close and it is absent, its stand-in in the coverage map closes,
  not the owner. The customer may have named the role so that the owner does not close alone. Decided by the maintainer.
