---
title: Versions, inputs and stale
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-004: Versions, inputs and stale

Covers D17, D20 to D24 and D48 of [concept 2.1](../concept/vision.md).

## Problem

Disciplines build on each other's work, and that work keeps changing. If a requirement changes after the design was
signed, someone has to notice. This needs an exact version, a known author and known inputs for everything, also for
drafts written by people and for items from other tools.

## Decision

Every artifact names the exact versions it was built on. Work may start from drafts, but acceptance follows the order
of the inputs. When an accepted input gets a new accepted version, what was built on the old one is **stale** until it
is checked again and signed. Items from other tools are accepted as **snapshots**, copies taken into the repository at
the review. If the tool moves on later (**drift**), that becomes a new draft.

| # | Decision |
| --- | --- |
| D17 | Downstream work may build on drafts; an artifact is accepted only after all inputs it consumed are accepted in the version it read |
| D20 | A new accepted version of an input makes acceptances built on the old one stale, one step at a time; stale is calculated, not stored; each needs a re-review and a signature before the change closes, also when it still holds |
| D21 | External items are accepted as snapshots captured into the repo at review, with hash, link and tool version |
| D22 | The accepted snapshot stays truth; a drift check turns later tool changes into a new draft, not a stale flag |
| D23 | Human drafts declare inputs in `consumes:` frontmatter; tooling pins versions; AI review flags undeclared inputs; the same applies to external snapshots |
| D24 | A human draft's provenance is its git commit; teams may require signed commits |
| D48 | Humans draft where they work; surfaces pre-fill `consumes:` from what the author opened or linked, and the author confirms (refines D23) |

## Options turned down

- **Start only from accepted inputs.** Disciplines could not work in parallel. A single request may still demand it.
- **A stored mark for stale.** It can be forgotten. A comparison of versions gives the same result again, also after a
  crash.
- **Everything downstream becomes stale at once.** A small correction would set off checks everywhere. It goes one
  step at a time, and stops where an artifact still holds.
- **"Still holds" without a signature.** It says that the same version is valid with a new input, and that is an
  acceptance.
- **Artifacts from earlier changes are checked later.** Current truth would contradict itself in the meantime.
- **Every edit in an external tool makes work stale.** Only a new accepted version counts. The edit becomes a draft
  first (D22).
- **A link alone for external items.** Accepted bytes would no longer be the reviewed bytes.

## Cost

- The change that alters an input carries the consequences and can grow beyond its plan. The owner then decides
  whether to go on.
- Each stale artifact costs a run and a signature, also when nothing has to be altered. By default a person may
  confirm several "still holds" in one go. An artifact that names a whole document as its input, not a single item,
  becomes stale with every new version of it.
- Authors have to declare their inputs. An input that was used but not declared is found only if the review notices
  it.
- Content that was there before Aidrid has no recorded inputs, so it never becomes stale. The review screen shows
  "inputs unknown".
- Each external tool needs a way to capture snapshots and to notice drift. Between two checks, drift goes unnoticed.
  How often to check is open (concept OP5).

## Related

- [Concept](../concept/vision.md), sections 2.7, 2.8 and 2.14
- [How it works](../concept/how-it-works.md): SUC-03
- [DDR-005](DDR-005-closing-and-concurrent-changes.md): stale artifacts keep a change from closing
