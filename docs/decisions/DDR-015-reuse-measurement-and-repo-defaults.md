---
title: Reuse, measurement and repo-defaults
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-015: Reuse, measurement and repo-defaults

Covers D42, D67, D69 and D75 of [concept 2.1](../concept/vision.md).

## Problem

Aidrid does not start from nothing. [SpecOrigin](https://github.com/promptware-works/SpecOrigin), an earlier framework
by the same maintainer (v1), already has parts that work.
[repo-defaults](https://github.com/promptware-works/repo-defaults) has rules for repositories shared by people and
agents. It has to be clear what is taken over, what is changed, and how anyone will know whether Aidrid is better.

## Decision

Aidrid is a new concept, not a new name for v1. It reuses most parts of v1, such as runs, planners, skills, input
tracking, git integration and ledgers. It changes orchestration across disciplines, the approval of plans, and how a
result becomes truth. This is about what the parts do; whether v1's code is used is a later architecture decision.
Aidrid follows repo-defaults. Measures are planned from the start and come from the records and the telemetry of the
runs.

| # | Decision |
| --- | --- |
| D42 | Aidrid reuses v1's run machinery, planners, skills, `consumes:`/fingerprints, integration and ledgers; it changes orchestration, PLAN & APPROVE and promotion as listed in concept section 4 |
| D67 | Measurement is planned from the start, derived from medium records and run telemetry (concept section 2.17); first comparisons against v1 and against one coding agent with a pull request |
| D69 | v1's profiles, planning effort and verification checkpoints carry over, as mapped in concept section 4 |
| D75 | Aidrid aligns with repo-defaults (concept section 2.19): change branches use the collecting branch, `main` holds only releases; AI counterparts read the repository's `AGENTS.md` |

## Options turned down

Section 4 of the concept lists what happens to each part of v1. These are the main parts that were not taken over as
they are; the reasons are in the records named:

- **Going on with v1 under a new name.** Aidrid uses what was learned since about how people and AI work together
  (concept, introduction).
- **One orchestrator across disciplines.** The dispatcher and the records take its place (DDR-007).
- **Approving each plan as the normal case.** It is now one of three modes (DDR-008).
- **One step that both judges and promotes.** It is split into the review of a draft (DDR-003) and the close of a
  change (DDR-005).
- **An AI that steps in for a person at a checkpoint.** This stays possible inside a run, never for an acceptance.

For measurement (D67) and repo-defaults (D75) the sources record no other options. One rule of repo-defaults is not
followed: the form of branch names (DDR-012).

## Cost

- Aidrid depends on parts of v1 that were made for a different model. They have to be adapted.
- The first comparisons need v1 runs and runs of a single coding agent on the same kind of work.
- Measures about people, such as review time per person, are sensitive. The concept does not say yet who may see them.
- When repo-defaults changes, Aidrid has to be checked against it again. One deviation is known: the branch names
  (DDR-012).

## Related

- [Concept](../concept/vision.md), sections 2.17, 2.19 and 4
- [Design principles](../concept/design-principles.md) 15
