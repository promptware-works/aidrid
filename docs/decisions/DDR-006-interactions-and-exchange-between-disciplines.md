---
title: Interactions and exchange between disciplines
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-006: Interactions and exchange between disciplines

Covers D29 to D31, D36, D80 and D88 of [concept 2.1](../concept/vision.md).

## Problem

Disciplines ask each other for work and for information all the time. Between people this happens in talk that nobody
finds again. Between agents it can become a chain of calls that nobody can follow. It has to be settled what is
recorded, how agents of different disciplines reach each other, and what happens while a question waits.

## Decision

Exchange between roles is recorded as one of five kinds of **interaction**. Agents of different disciplines exchange
only through these records, and no run stays alive to wait for an answer. Talk itself is not recorded, only its
confirmed outcome. Most questions do not block: the run goes on with a stated assumption. If a question blocks, the
run ends, and a new one goes on when the answer is there.

| # | Decision |
| --- | --- |
| D29 | Five interaction kinds (question, request, proposal, decision, notice), each with a status; unresolved questions, requests and proposals block close; a request can also be superseded or withdrawn; a deferred finding becomes a request in the target change |
| D30 | Conversation stays in its tool, among people and between a person and an agent; only outcomes are recorded, linked to the source, drafted by AI and confirmed by a participant |
| D31 | Exchanges among helpers of one discipline inside a run stay in the sealed run; those with another discipline or a human become interactions; a conversation is recorded only by its outcome (D85) |
| D36 | Interactions are addressed to a discipline; the AI counterpart answers by default; senders may address the human; the AI escalates when judgment is needed |
| D80 | Agents of different disciplines exchange only through records, as asynchronous requests and questions; the asking run ends. There is no synchronous consultation between disciplines and no dialog between two running agents |
| D88 | A question blocks only at an escalation point or when a wrong assumption would waste the work that follows; otherwise the run goes on with a stated assumption. While a blocking question waits: reminder, stand-in, change owner. Silence is never an answer |

## Options turned down

- **A consultation:** a question inside the asking run, answered at once by a read-only instance of the other
  discipline. It was decided on 2026-12-28 and withdrawn a day later. It started agents past the dispatcher, so the
  provider map, the other discipline's autonomy mode and the cap on parallel runs did not apply, and it left no
  record. It also added little, because the answering agent knew only accepted artifacts, which the asking run can
  read itself.
- **A dialog between two running agents.** No case was found that questions and an amended draft do not cover. It is
  not cheaper either, because a live instance also sends its whole conversation with every turn. If a case appears, a
  dialog needs limits on turns, time and budget, its transcript in the medium, and a guard against deadlock.
- **Two agents settle a gap between themselves.** The decision would sit outside the medium.
- **Technical tickets for the traffic between agents.** Tickets are for what people plan and track.
- **Copying chats and meetings into the medium.** Only what was agreed matters for later work.
- **Every question blocks.** A person's attention is scarce, and most work can go on.
- **A deadline that turns silence into a yes or a no.** Silence is never an answer.
- **The change owner answers for every discipline.** They may reassign or withdraw a question, but not answer for a
  discipline that they neither hold nor stand in for.

## Cost

- More runs, and each has to rebuild its context from the medium. A question that blocks takes two further runs: one
  that answers and one that goes on. If a person answers, it takes only the second.
- Work done on a wrong assumption has to be done again.
- A question that nobody answers keeps the change from closing, even if it does not block the work.
- Someone has to confirm the outcome of a conversation. If nobody does, it is not recorded.
- The waiting times (a reminder after one working day, the stand-in after two, the owner after three) are starting
  values without evidence.

## Related

- [Concept](../concept/vision.md), sections 2.10 and 2.11
- [How it works](../concept/how-it-works.md): AUC-02, AUC-03 and HUC-04
- [DDR-007](DDR-007-dispatcher-providers-and-configuration.md): what happens to a request once it is recorded
- [DDR-010](DDR-010-channels-surfaces-conversations-and-commands.md): conversations between a person and an agent
