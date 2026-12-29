---
title: Disciplines, coordinator and business processes
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-009: Disciplines, coordinator and business processes

Covers D40, D68, D77 and D97 of [concept 2.1](../concept/vision.md).

## Problem

Teams differ in their disciplines and in how they work: one has an intake, another a security approval for every
design. Aidrid must fit them without becoming a different system for each. And some work belongs to no discipline: a
request without an addressee, or two changes that get in each other's way.

## Decision

Disciplines are a catalog that can grow by one rule: an AI counterpart and an entry in the coverage map. Aidrid starts
with seven disciplines and the **coordinator**, which looks after what has no other addressee. **Business processes**
are what people do and how. Aidrid brings a default for them, and the customer may change it within the limits that
DDR-016 names, down to the baseline. **Technical processes** are what agents and the system do; they know no business
step. The test: if a person does it, or if another customer would do it differently, it is business.

A customer also has processes of its own, such as an intake. They are built from the processes of Aidrid, with settings
and skills, and add no mechanism.

| # | Decision |
| --- | --- |
| D40 | Disciplines are a catalog (AI counterpart + coverage entry); baseline is pm, re, uxui, arch, dev, qa, sec and the coordinator; integration is a mechanism; stakeholders act through a human role |
| D68 | Further disciplines (operations, data, ML, compliance, technical writing, …) are added later through the catalog rule (D40); no design needed now |
| D77 | The coordinator is a discipline of its own, one per project: it attaches work without an addressee, proposes changes, priorities and splits, and looks for overlaps; it only drafts and proposes |
| D97 | Business processes are what people do and how they do it. Aidrid brings a default for each value and rule, and the customer may change it through settings and skills. Only the baseline and the limits in DDR-016 are fixed; the baseline can be tightened, never loosened. Technical processes are what agents and the system do. They are the same for every customer, except for the values that the customer sets |

In D97, "baseline" means the minimum rules that no team may loosen (D100, DDR-016), not the starting set in D40.

## Options turned down

- **Everything that is the same for every customer is technical,** as D97 said until 2026-12-29. Reviewing, signing and
  closing would be technical although people do them, and decisions about people's work were spread over the technical
  records.
- **Carrying agile, waterfall or another method into Aidrid.** The aim is to finish a change. Ceremonies and ticket
  hierarchies exist only where they help with that.
- **Business steps in the technical processes,** such as a fixed intake. Every customer would have to work that way.
- **One coordinator per change.** It could not see overlaps between changes.
- **A coordinator that decides on priority and scope.** It is an agent and could be manipulated. It proposes, and the
  change owner decides. Across changes, the owners decide, and if they do not agree, the person who covers the
  coordinator there.
- **All assignments go through the coordinator.** People may give work to a discipline directly, especially small
  things. The coordinator is informed.
- **Integration as a discipline,** like the scope of that name in SpecOrigin v1. It is the governed way in which work
  is delivered into the product, and every discipline uses it.
- **Customers and sponsors as disciplines.** They take part through a human role, usually pm.
- **Designing more disciplines now,** such as operations or data. They can be added later without changing the model.

## Cost

- Aidrid brings defaults for what people do, but no ready process of a customer. One who needs an intake or a security
  approval has to build it from settings and skills.
- If a process of a customer cannot be built from those of Aidrid, a building block is missing, and Aidrid itself has to
  be extended.
- The coordinator is one more agent that needs a provider and a person who covers it: the change owner within a
  change, and across changes whoever the settings name (default: pm, D105).
- Adding a discipline is more than adding an agent: someone has to hold it or stand in.

## Related

- [Concept](../concept/vision.md), sections 1 and 2.13
- [How it works](../concept/how-it-works.md), section 1
- [Design principles](../concept/design-principles.md) 1 and 7
- [DDR-016](DDR-016-what-the-customer-decides.md): the baseline, and what a customer may change

## Amendments

- **2026-12-30, D97:** the limits in DDR-016 are fixed too, not only the baseline. For example, only the owner resumes a
  change, and nothing in the inbox is hidden. Decided by the maintainer.
