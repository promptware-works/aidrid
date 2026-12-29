---
title: Two layers on one shared medium
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-001: Two layers on one shared medium

Covers D1 to D3, D5, D6 and D8 of [concept 2.1](../concept/vision.md).

## Problem

AI agents can work in every discipline of software development, not only in coding. People do too, but few teams have
a person for each discipline. It has to be settled how the two sides are arranged, where they meet, and where the
truth is when people talk in many tools and agents write in parallel.

## Decision

There is a human layer and an AI layer. People communicate through channels such as chat and tickets (the **Exchange
Space**), agents through the **Routing Space**. Both work on one shared medium, the repository. The AI layer covers
every discipline; a human role may be missing. A human role and its AI counterpart are linked by review (D4,
DDR-003). The medium is organized by **change**, the unit of work, such as a feature (DDR-002).

| # | Decision |
| --- | --- |
| D1 | Two layers (human and AI), each with its own communication space |
| D2 | Exchange Space and Routing Space share one medium |
| D3 | The AI layer covers every discipline; human roles are optional |
| D5 | The shared medium lives in the repo; artifacts in external tools are linked with a snapshot or hash |
| D6 | The medium holds accepted artifacts, work in progress, interactions and review records |
| D8 | The medium is organized by change; each artifact records its owning discipline; closed changes consolidate into current truth — in git: D61 |

## Options turned down

- **Truth in the tools where people work,** such as a ticket system or a design tool. A review could then not say what
  exactly it saw. Those tools are linked, with a snapshot or a hash (D5).
- **Truth folders per scope,** as in SpecOrigin v1. Aidrid still keeps current truth per discipline, but it changes
  only when a change closes (D8, D26). The sources record this difference, not a reason for it.

The sources record no other options for the two layers themselves (D1 to D4). The [survey of related
work](../concept/research/sota-2026-12-28.md) found methods that pair human roles with agents, such as BMAD, but none
that combines review in both directions with a stand-in for a missing role. So this is Aidrid's own position (design
principle 13), not a proven pattern.

## Cost

- Every discipline needs an AI counterpart, also where nobody in the team can judge its work well. DDR-003 says who
  signs then.
- People who never used git now depend on a repository. They need surfaces that hide it (DDR-010).
- Items from other tools have to be captured before they can be accepted (DDR-004).
- Everything depends on one medium. While it cannot be reached, no new run starts.

## Related

- [Concept](../concept/vision.md), sections 2.1 to 2.4
- [Design principles](../concept/design-principles.md) 5 and 13
- [Survey of related work](../concept/research/sota-2026-12-28.md)
- [DDR-003](DDR-003-independent-review-a-human-signs.md): the review between a human role and its AI counterpart (D4)
- [DDR-012](DDR-012-branches-records-and-repositories-in-git.md): the medium in git
