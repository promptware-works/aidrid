---
title: How people work with Aidrid
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-017: How people work with Aidrid

Covers D23, D30, D44, D48, D49, D86 and D87 of [concept 2.1](../concept/vision.md).

## Problem

Agents produce more than people can read, and people work in many places: an editor, a chat, a meeting, a design tool.
They need to see what waits for them, give clear orders, get help with their own drafts, and say what they built on.
None of this may flood them, and nothing they say in passing may count as an order.

## Decision

Each person has an **inbox** with what needs them; only what blocks others is pushed. Seven fixed **commands** operate
the system. In a **direct session** a person works with their own assistant, and what comes out is their own draft.
People draft where they already work and confirm which inputs they used. Talk stays where it happened; only its
outcome is recorded, after someone who took part has confirmed it.

Where a decision says "by default", the customer may change it within the limit that it names (DDR-016).

| # | Decision |
| --- | --- |
| D23 | Human drafts declare inputs in `consumes:` frontmatter; tooling pins versions; AI review flags undeclared inputs; the same applies to external snapshots |
| D30 | Conversation stays in its tool, among people and between a person and an agent; only outcomes are recorded, linked to the source, drafted by AI and confirmed by a participant |
| D44 | Each human has a personal inbox derived from the medium; by default ordered: blocking escalations, reviews others wait on, other reviews, addressed interactions, owned-change status; the customer may change the order, but nothing that waits for the person is hidden |
| D48 | Humans draft where they work; surfaces pre-fill `consumes:` from what the author opened or linked, and the author confirms (refines D23) |
| D49 | Attention protection: inbox is pull by default; by default only blocking questions, escalations and reviews others wait on are pushed, to the channel the person prefers, and the rest is a batched digest per change; the customer may change what is pushed, but blocking escalations always are |
| D86 | Seven commands operate the system from any channel, by exact match and without an agent: answer, confirm, decline, pause, request, status, help |
| D87 | A direct session is the person's assistant with a discipline's skills, always a new instance and started by the person; what it helps to write is the person's draft; it records the external content that it opens, and the draft is then tainted; nobody can talk to a run that works on a request |

## Options turned down

- **Copying chats and meetings into the medium.** Only what was agreed matters for later work.
- **Commands in free text.** A confirmation must be exact. Commands must also work when no agent is available or the
  budget is used up.
- **Talking to a run that works on a request.** What was said would change its result without being among its inputs.
  A person can pause the change or replace the request.
- **Pushing everything.** Only blocking questions, escalations and reviews that others wait for are pushed
  by default.
- **An inbox that a customer can cut down.** A setting that hides an item would make it disappear silently. The order
  may change, the content may not.

## Cost

- Authors have to declare their inputs. An input that was used but not declared is found only if the review notices
  it.
- Someone has to confirm the outcome of a conversation. If nobody does, it is not recorded.
- The team does not see a direct session, and the provider map and the budget of the change do not apply to it. It
  keeps the rights of the person, also after it has opened external content (concept section 2.18). Only a signature is
  out of its reach (D108, DDR-003).
- In chat nobody can sign, resume, close or abandon a change, set its mode or owner, replace, take over or withdraw a
  request, or change governance; there is only a link. A new change can only be proposed.
- If a customer pushes more than the default, people may stop reading what is pushed.

## Related

- [Concept](../concept/vision.md), sections 2.8, 2.10 and 2.14
- [How it works](../concept/how-it-works.md): HUC-03 and HUC-04
- [Design principles](../concept/design-principles.md) 3
- [DDR-004](DDR-004-versions-inputs-and-stale.md): what the declared inputs are used for
- [DDR-010](DDR-010-channels-surfaces-and-conversations.md): channels, surfaces and conversations with an agent
- [DDR-011](DDR-011-trust-boundary-and-residual-risk.md): tainted drafts
- [DDR-016](DDR-016-what-the-customer-decides.md): what a customer may change
