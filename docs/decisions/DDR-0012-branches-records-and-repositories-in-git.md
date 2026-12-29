---
title: Branches, records and repositories in git
status: Proposed
created: 2026-12-29
accepted:
supersedes:
superseded_by:
---

# DDR-0012: Branches, records and repositories in git

Covers D61, D64, D66, D83 and D84 of [concept 2.1](../concept/vision.md).

## Problem

The shared medium is a git repository. Changes, zones, reviews and records need a place in it that ordinary git tools
and the branch protection of a git host can handle. A project may also have more than one repository.

## Decision

Each change has a change branch for what is accepted, working branches for drafts, and a records branch. Records stay
out of the product. The record in the repository counts, whatever the git host shows. A project has one **home
repository** for its settings and records, and one or more **member repositories** for the product.

| # | Decision |
| --- | --- |
| D61 | Each change has one change branch off the collecting branch (accepted zone), one working branch per contributor, each person and each AI counterpart (working zone), and one records branch (D83); the collecting branch holds current truth, `main` only releases |
| D64 | Records are committed directly to the records branch by authenticated surfaces and tooling; drafts reach the change branch only through review merges, besides merges from the collecting branch (D65); branch protection enforces who writes where |
| D66 | Surfaces commit as the authenticated person, never a shared bot account; each AI counterpart commits under its own agent identity; teams may require signed commits |
| D83 | Records live on branches of their own: `records/CH-042` for an open change, `records/unassigned` without a change, `records/closed` for all closed changes; they never reach the product tree and are never moved or deleted; a team may use a separate records repository |
| D84 | A project has one home repository (`.aidrid/`, records) and one or more member repositories (product branches only); a change closes in each member repository in a declared order, its records last; a partly closed change can be resumed |

The branch names `change/`, `work/`, `run/` and `records/` differ from the form `type/description` in repo-defaults
(DEF-004.R10). A repository that works with Aidrid therefore has to record an exception. This repository does not use
such branches yet, so it needs none now.

## Options turned down

- **Records on the change branch,** as in concept 2.0. They would reach the product with the close. Now only a trailer
  on the review merge does.
- **One records branch for all open changes.** Everyone who writes would compete for the same branch.
- **Moving or deleting records** when a request finds its change. A request without a change ends as attached or
  declined, and its record stays.
- **The approval on the git host as the truth.** The model would depend on one host. An approval there may produce the
  record.
- **A shared bot account.** It would hide who did what. Every commit belongs to a person or a named agent.
- **Each repository as its own project.** A feature across three repositories would become three changes that know
  nothing of each other.
- **One of the code repositories as the home** of a project with several. Settings and records belong to the project
  as a whole, so they get a repository of their own.

## Cost

- Many branches per change, and they need protection rules that keep apart who may write where. How this is enforced
  is open (concept OP11).
- Git cannot merge into several repositories at once. For a short time one has the change and another does not. The
  change then shows as partly closed and can be resumed.
- Many writers on one records branch have to retry when it has moved. This still needs a test ([implementation
  notes](../implementation/implementation-notes.md), section 7).
- In a public repository the records are public too, although they are not part of the product.
- A project with several repositories needs one more.

## Related

- [Concept](../concept/vision.md), sections 2.4, 2.16 and 2.19
- [How it works](../concept/how-it-works.md): section 2 and HUC-07
- [DDR-0005](DDR-0005-closing-and-concurrent-changes.md): when a change may close
- [DDR-0013](DDR-0013-audiences-who-may-see-what.md): what may not be in a public repository
