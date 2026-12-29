---
title: Closing and concurrent changes
status: Proposed
created: 2026-12-29
accepted:
supersedes:
superseded_by:
---

# DDR-0005: Closing and concurrent changes

Covers D25 to D28, D41, D65 and D99 of [concept 2.1](../concept/vision.md).

## Problem

Several changes are open at the same time and may alter the same things. Current truth must never hold half a feature,
and one change must not silently undo another. It has to be settled when a change may close, and what happens to the
others when it does.

## Decision

A change records only what it alters, compared with the version it started from. It reaches current truth in one step,
when its owner closes it and the **close gate** is met. The first to close wins; the others adapt. Overlaps are
reported early but stop nothing.

| # | Decision |
| --- | --- |
| D25 | A change holds deltas against the `current/` version it started from (its base) — in git: D65 |
| D26 | Current truth updates all at once when the change closes; its owner closes it after the close gate (all accepted, none stale, all findings dispositioned, not paused, changes that must close first are closed) — gate extended by D29 |
| D27 | A clean delta apply needs no new review; a merge needing judgment is drafted by AI and signed by the discipline's human — in git: D65 |
| D28 | Concurrent changes: first to close wins, one close at a time; the others' affected artifacts go stale and are rebased (AI drafts, human re-signs); overlaps are flagged early (D99) — in git: D65 |
| D41 | Artifacts without items change by whole replacement; overlapping replacements take the judgment path |
| D65 | Delta = change branch diff against the collecting branch; close = merge into it, never a squash; clean = no conflicts; concurrent changes = merge of the collecting branch into the change branch, then the comparison for stale artifacts and the automatic checks |
| D99 | Three kinds of overlap between changes: same item, input, same topic. Nothing stops; the owners may set an order of closing, move a part or join the changes; automatic checks run again after every merge of the collecting branch |

## Options turned down

- **Copies of whole artifacts instead of deltas.** Reviews should focus on what was actually altered. Only artifacts
  without items, such as a diagram, are replaced as a whole (D41).
- **Rebasing the change branch in git,** as first planned for concept 2.0. It rewrites reviewed commits, so the
  signatures would point to commits that no longer exist. The collecting branch is merged in instead.
- **Squashing at close.** The trailers with the signatures would not reach the collecting branch.
- **Stopping work when two changes overlap.** An overlap is not an error, and many settle themselves.
- **Comparing file names only.** In one [benchmark](../concept/research/sota-2026-12-28.md), 47% of merge conflicts
  came from changes with no common file. So inputs are compared too, and the coordinator looks for a common topic.
- **Adapting only just before the close.** It saves some checks, but people would work for days on something that is
  no longer true.
- **Tooling that settles a conflict by itself.** It never chooses a side; an agent drafts and a person signs.
- **Trusting a merge without conflicts.** It shows only that the texts fit together. The automatic checks run again.

## Cost

- Whoever closes second does the extra work, and may have to sign again.
- One open question, request or proposal is enough to keep a change open.
- Only one close at a time reaches the collecting branch, so closes can queue up.
- An overlap by topic is an estimate and can be missed. Work that is not in the medium yet cannot be compared.
- Close requests cannot be squashed, so a repository that squashes everything has to change that setting.

## Related

- [Concept](../concept/vision.md), section 2.9
- [How it works](../concept/how-it-works.md): HUC-07 and SUC-04
- [DDR-0012](DDR-0012-branches-records-and-repositories-in-git.md): closing in several repositories
