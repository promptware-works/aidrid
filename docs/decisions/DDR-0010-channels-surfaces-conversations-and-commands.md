---
title: Channels, surfaces, conversations and commands
status: Proposed
created: 2026-12-29
accepted:
supersedes:
superseded_by:
---

# DDR-0010: Channels, surfaces, conversations and commands

Covers D43 to D45, D47, D49, D50, D52, D76 and D85 to D87 of [concept 2.1](../concept/vision.md).

## Problem

A developer works in the IDE; a product manager may never open git. People ask, give feedback and think aloud, mostly
without wanting to set anything off. They need to reach the AI layer from where they work, without truth spreading
over many tools, without a remark becoming an order, and without being flooded by what agents produce.

## Decision

There is one medium and many **surfaces**, and no surface holds truth. **Channels** such as chat and tickets are
connected through one **exchange gateway** that makes no judgments. Talking changes nothing; only a confirmed outcome
does. Seven fixed **commands** operate the system. An agent starts contact only with a record.

| # | Decision |
| --- | --- |
| D43 | One medium, many surfaces: surfaces hold no state; every human write is a commit by that person, with the surface in the commit metadata |
| D44 | Each human has a personal inbox derived from the medium, ordered: blocking escalations, reviews others wait on, other reviews, addressed interactions, owned-change status |
| D45 | Surface families: assistant in IDE/CLI, web view, channels (chat, meetings, tickets), with the capabilities in concept section 2.14; stakeholders get read-only web access |
| D47 | The review screen shows the delta, inputs and their state, findings with dispositions, stale reasons and provenance; an AI summary on top never replaces the delta |
| D49 | Attention protection: inbox is pull by default; only blocking questions, escalations and reviews others wait on are pushed, to the channel the person prefers; the rest is a batched digest per change |
| D50 | A surface assistant acts for the human, drafts only, never signs or answers without confirmation, and is distinct from the AI counterpart, also in a direct session with that discipline's skills (D87) |
| D52 | Phasing: IDE/CLI assistant plus chat notifications first, git host web UI as interim web view, dedicated web view later |
| D76 | The Exchange Space consists of channels, connected through one exchange gateway with an adapter per channel; channels carry conversation, truth stays in the medium; the record wins over later edits in a channel; the gateway makes no judgments, and posts go out only through checked code |
| D85 | A conversation between a person and an agent is one run per thread; it can read and reply but changes nothing; only its confirmed outcome becomes a record |
| D86 | Seven commands operate the system from any channel, by exact match and without an agent: answer, confirm, decline, pause, request, status, help |
| D87 | A direct session is the person's assistant with a discipline's skills, always a new instance and started by the person; what it helps to write is the person's draft; nobody can talk to a run that works on a request |

## Options turned down

- **Keeping a ticket and its record in step in both directions.** The record wins. A later edit in the ticket becomes
  a new interaction.
- **The gateway works out what a message means.** It may not judge content. It looks only at who wrote, in which
  thread, and whether it is a fixed command.
- **One run per message.** Each would read everything again, start slowly and lose the reasoning behind earlier
  replies. One run holds the whole conversation.
- **Commands in free text.** A confirmation must be exact. Commands must also work when no agent is available or the
  budget is used up.
- **A record for every conversation.** Only the outcome matters for later work.
- **Talking to a run that works on a request.** What was said would change its result without being among its inputs.
  A person can pause the change or replace the request.
- **Agents that start by chatting.** Attention is scarce, the run has usually ended when the person reads it, and
  things get lost in a chat.
- **One thread per discipline, or one per change.** The first mixes changes, the second mixes disciplines. So there is
  one for each discipline in a change. No outside evidence supports this choice.
- **Pushing everything.** Only blocking questions, escalations and reviews that others wait for are pushed.
- **A web view of our own first.** The assistant in the IDE and chat notifications come first. The web view of the git
  host serves in the meantime.

## Cost

- Each channel needs an adapter, and each channel identity a verified link to a team member.
- An outcome needs one more step, the confirmation. If it is forgotten, the outcome is not recorded.
- Until there is a web view, people outside development work with the git host's pages.
- The team does not see a direct session, and the provider map and the budget of the change do not apply to it.
- Signing, closing and changes to governance are not possible in chat, only through a link.

## Related

- [Concept](../concept/vision.md), sections 2.1 and 2.14
- [How it works](../concept/how-it-works.md): section 2, HUC-02 and HUC-03
- [DDR-0013](DDR-0013-audiences-who-may-see-what.md): what an agent may say in a public channel
