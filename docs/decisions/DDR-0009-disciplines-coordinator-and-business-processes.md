---
title: Disciplines, coordinator and business processes
status: Proposed
created: 2026-12-29
accepted:
supersedes:
superseded_by:
---

# DDR-0009: Disciplines, coordinator and business processes

Covers D40, D68, D77 and D97 of [concept 2.1](../concept/vision.md).

## Problem

Teams differ in their disciplines and in how they work: one has an intake, another a security approval for every
design. Aidrid must fit them without becoming a different system for each. And some work belongs to no discipline: a
request without an addressee, or two changes that get in each other's way.

## Decision

Disciplines are a catalog that can grow by one rule: an AI counterpart and an entry in the coverage map. The baseline
is seven disciplines and the **coordinator**, which looks after what has no other addressee. Technical processes are
the same for every customer. Business processes are built from them, with settings and skills. The test: if another
customer would do it differently, it is business.

| # | Decision |
| --- | --- |
| D40 | Disciplines are a catalog (AI counterpart + coverage entry); baseline is pm, re, uxui, arch, dev, qa, sec and the coordinator; integration is a mechanism; stakeholders act through a human role |
| D68 | Further disciplines (operations, data, ML, compliance, technical writing, …) are added later through the catalog rule (D40); no design needed now |
| D77 | The coordinator is a discipline of its own, one per project: it attaches work without an addressee, proposes changes, priorities and splits, and looks for overlaps; it only drafts and proposes |
| D97 | Technical processes are the same for every customer and know no business step; business processes are built from them through settings and skills; the baseline is technical |

## Options turned down

- **Carrying agile, waterfall or another method into Aidrid.** The aim is to finish a change. Ceremonies and ticket
  hierarchies exist only where they help with that.
- **Business steps in the technical processes,** such as a fixed intake. Every customer would have to work that way.
- **One coordinator per change.** It could not see overlaps between changes.
- **A coordinator that decides on priority and scope.** It is an agent and could be manipulated. It proposes, and the
  change owner decides.
- **All assignments go through the coordinator.** People may give work to a discipline directly, especially small
  things. The coordinator is informed.
- **Integration as a discipline,** as in SpecOrigin v1. It is a mechanism that every discipline uses.
- **Customers and sponsors as disciplines.** They take part through a human role, usually pm.
- **Designing more disciplines now,** such as operations or data. They can be added later without changing the model.

## Cost

- Out of the box, Aidrid has no business process. A customer has to build one from settings and skills.
- If a business process cannot be built from the technical ones, a building block is missing, and Aidrid itself has to
  be extended.
- The coordinator is one more agent that needs a provider and a person who covers it, by default pm across changes.
- Adding a discipline is more than adding an agent: someone has to hold it or stand in.

## Related

- [Concept](../concept/vision.md), sections 1 and 2.13
- [How it works](../concept/how-it-works.md), section 1
- [Design principles](../concept/design-principles.md) 1 and 7
