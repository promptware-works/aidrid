---
title: Changes, runs and attempts
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-002: Changes, runs and attempts

Covers D9 to D12, D32, D62, D81, D82 and D90 of [concept 2.1](../concept/vision.md).

## Problem

A feature takes days or weeks and needs several disciplines. A single run of an agent is much shorter and may crash.
Work needs a unit that people can follow and own, and a smaller one that can be repeated safely. It must also be clear
what an agent may do beyond what it was asked for.

## Decision

A **change** is the unit of work, with exactly one human owner. It holds many **runs**. A run is one sealed cycle of
one discipline's AI, done by a fresh instance that ends with it. What later work needs is in the medium. Each try at a
run is an **attempt** with a branch of its own. Its records and its completion go in with one final commit, so it has
done either everything or nothing. This holds for runs on a request. A conversation is a run too, but it writes
nothing and is not repeated (DDR-010).

A run on a request does only what the request asks, and reports what else it notices.

| # | Decision |
| --- | --- |
| D9 | A change holds many runs; each run belongs to at most one change |
| D10 | Runs stay sealed; a change's working zone references run outputs (run id + hash) and stores human drafts directly; review copies the exact accepted version; a run is a fresh instance and ends with its work — in git: D62, D63 |
| D11 | Runs outside a change are allowed, but their outputs reach the accepted zone only through a change |
| D12 | Any human role can open a change, also by marking a ticket; AI agents can propose one for a human to confirm |
| D32 | A change has exactly one human owner: its opener (or the confirmer of an AI proposal); ownership is transferable, recorded as a decision; a deputy steps in for absences (D89) |
| D62 | A run's sealed output is a commit with its run-lock on the branch of its attempt, to which the counterpart's working branch is then moved; that commit is the reference |
| D81 | Each attempt of a run has its own branch and hands in its records and its completion in one commit; the first completion in the medium counts; a lost run is repeated from the beginning, within a limit |
| D82 | A run on a request does only what the request asks and ends with one of four outcomes, as a field: done, waits, unfinished, declined |
| D90 | Agents report what their request does not cover, as an escalation, a request, a proposal or a line in the result; the number of proposals for new changes per run is limited; a declined proposal does not return without new facts |

## Options turned down

- **Long-lived agents.** The memory of a change is the medium, not an agent. This keeps context, cost and taint (the
  mark of external content) from leaking between changes.
- **Runs write directly to the counterpart's working branch,** as in concept 2.0. Pushes to several repositories do
  not land together, so a lost attempt can leave half of its work there. With a branch for each attempt the next one
  starts clean, also with a single repository.
- **Going on from what a lost attempt left.** Nobody knows how complete it is, so it is never read.
- **Records first, completion later.** A lost attempt could then have started other work, although it never counts.
- **Repairing on the way what the agent notices.** The reviewer would find alterations that nobody asked for. The
  agent reports them instead (D90).
- **Proposals without a limit.** Agents find something to improve everywhere, and a person's attention is scarce.
- **A second confirmation after a person has marked a ticket.** Any human role may open a change, so the mark is
  enough.

## Cost

- A lost run starts from the beginning, and lost attempts count towards the budget of the change. Saving intermediate
  states is still open (concept OP12).
- A new run has to rebuild its context from the medium.
- Attempts leave branches behind. When they are removed is open, and so is what happens when two runs of the same
  counterpart overlap ([implementation notes](../implementation/implementation-notes.md), section 13).
- The limits are starting values without evidence: three attempts, three proposals for new changes per run.

## Related

- [Concept](../concept/vision.md), sections 2.5 and 2.10
- [How it works](../concept/how-it-works.md): HUC-02, AUC-01, AUC-05 and SUC-01
- [DDR-008](DDR-008-autonomy-escalation-bounds-and-intervention.md): how the owner steers and stops a change
- [DDR-010](DDR-010-channels-surfaces-conversations-and-commands.md): conversations, the runs without a request
