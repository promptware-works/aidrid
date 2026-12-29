---
title: Reuse, measurement and repo-defaults
status: Proposed
created: 2026-12-29
accepted:
supersedes:
superseded_by:
---

# DDR-0015: Reuse, measurement and repo-defaults

Covers D42, D67, D69 and D75 of [concept 2.1](../concept/vision.md).

## Problem

Aidrid does not start from nothing. [SpecOrigin](https://github.com/promptware-works/SpecOrigin), an earlier framework
by the same maintainer (v1), already has parts that work.
[repo-defaults](https://github.com/promptware-works/repo-defaults) has rules for repositories shared by people and
agents. It has to be clear what is taken over, what is changed, and how anyone will know whether Aidrid is better.

## Decision

Aidrid is a new concept, not a new name for v1. It reuses v1's parts for a single run and replaces those that work
across disciplines. It follows repo-defaults. Measures are planned from the start and come from the records.

| # | Decision |
| --- | --- |
| D42 | Aidrid reuses v1's run machinery, planners, skills, `consumes:`/fingerprints, integration and ledgers; it changes orchestration, PLAN & APPROVE and promotion as listed in concept section 4 |
| D67 | Measurement is planned from the start, derived from medium records and run telemetry (concept section 2.17); first comparison against v1 |
| D69 | v1's profiles, planning effort and verification checkpoints carry over, as mapped in concept section 4 |
| D75 | Aidrid aligns with repo-defaults (concept section 2.19): change branches use the collecting branch, `main` holds only releases; AI counterparts read the repository's `AGENTS.md` |

## Options turned down

Section 4 of the concept lists what happens to each part of v1. These were not taken over as they are:

- **One orchestrator across disciplines.** The dispatcher and the records take its place (DDR-0007).
- **Approving each plan as the normal case.** It is now one of three modes (DDR-0008).
- **One step that both judges and promotes.** It is split into the review of a draft (DDR-0003) and the close of a
  change (DDR-0005).
- **An AI that steps in for a person at a checkpoint.** This stays possible inside a run, never for an acceptance.

For measurement (D67) and repo-defaults (D75) the sources record no other options.

## Cost

- Aidrid depends on parts of v1 that were made for a different model. They have to be adapted.
- The first comparison needs v1 runs on the same kind of work.
- Measures about people, such as review time per person, are sensitive. The concept does not say yet who may see them.
- When repo-defaults changes, Aidrid has to be checked against it again. One deviation is known: the branch names
  (DDR-0012).

## Related

- [Concept](../concept/vision.md), sections 2.17, 2.19 and 4
- [Design principles](../concept/design-principles.md) 15
