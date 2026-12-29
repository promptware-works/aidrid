# Decision records

Lasting choices about Aidrid itself: what was decided, what was turned down, and what it costs. There are two series,
each with its own numbers:

| Series | Answers | For example |
| --- | --- | --- |
| **DDR**, design decision record | How does Aidrid work? It is part of the concept and holds however Aidrid is built. | Providers fetch their runs; the dispatcher never pushes. |
| **ADR**, architecture decision record | How is Aidrid built? Technology, components, formats, protocols. | The product in which the run queue is stored. |

**Which one is it?** If Aidrid were built again with other technology, would the decision still hold? If yes, it is a
DDR. An ADR follows the DDRs; if it cannot, the DDR is changed first. "Design" means the design of Aidrid here, not the
discipline uxui.

New records start from the [template](TEMPLATE.md). The file name begins with the series and the next free number in
three digits, such as `DDR-018-short-name.md`. How a decision is made is in [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Design decision records

They group the decisions of [concept 2.1](../concept/vision.md) by topic. The numbers D1 to D99 come from the concept
and stay with their decision, because the other documents refer to them; D100 to D108 are new. To find one, search this
folder for its number, for example `| D37 |`.

The records form three clusters. **Business processes** are what people do and how, and what a customer may set.
**Technical processes** are what agents and the system do (D97). A few decisions stay with the other kind because they
share their reasons with it: D70, D93, D94 and D99 are about people but stand in technical records, D38 and D59 the
other way round.

**Status.** The maintainer accepted DDR-001 to DDR-015 on 2026-12-29, after a
[review](reviews/2026-12-29-ddr-001-to-015.md) and with the changes that it led to. On the same day the records were
regrouped into the clusters: 15 decisions moved to another record, and D12, D26, D44, D49, D89 and D97 have a new text.
The maintainer accepted the four records that hold those six decisions or are new (DDR-008, DDR-009, DDR-016 and
DDR-017) the same day. Later amendments are dated and stand at the end of a record.

**If a record and the concept differ,** the record wins until the maintainer decides. Report the difference, do not
correct it silently: the record may be the one that is wrong.

### Business processes: what people do and what a customer may set

| Record | Topic | Decisions | Status |
| --- | --- | --- | --- |
| [DDR-003](DDR-003-independent-review-a-human-signs.md) | Independent review, a human signs | D4, D7, D13 to D16, D18, D19, D38, D46, D51, D91 and D108 | Accepted |
| [DDR-008](DDR-008-owning-and-steering-a-change.md) | Owning and steering a change | D12, D26, D32, D34, D35, D37, D59, D88 and D89 | Accepted |
| [DDR-009](DDR-009-disciplines-coordinator-and-business-processes.md) | Disciplines, coordinator and business processes | D40, D68, D77 and D97 | Accepted |
| [DDR-016](DDR-016-what-the-customer-decides.md) | What the customer decides | D39, D98 and D100 to D107 | Accepted |
| [DDR-017](DDR-017-how-people-work-with-aidrid.md) | How people work with Aidrid | D23, D30, D44, D48, D49, D86 and D87 | Accepted |

### Technical processes: what agents and the system do

| Record | Topic | Decisions | Status |
| --- | --- | --- | --- |
| [DDR-001](DDR-001-two-layers-on-one-shared-medium.md) | Two layers on one shared medium | D1 to D3, D5, D6 and D8 | Accepted |
| [DDR-002](DDR-002-changes-runs-and-attempts.md) | Changes, runs and attempts | D9 to D11, D62, D81, D82 and D90 | Accepted |
| [DDR-004](DDR-004-versions-inputs-and-stale.md) | Versions, inputs and stale | D17, D20 to D22 and D24 | Accepted |
| [DDR-005](DDR-005-closing-and-concurrent-changes.md) | Closing and concurrent changes | D25, D27, D28, D41, D65 and D99 | Accepted |
| [DDR-006](DDR-006-interactions-and-exchange-between-disciplines.md) | Interactions and exchange between disciplines | D29, D31, D36 and D80 | Accepted |
| [DDR-007](DDR-007-dispatcher-providers-and-configuration.md) | Dispatcher, providers and configuration | D33, D78 and D79 | Accepted |
| [DDR-010](DDR-010-channels-surfaces-and-conversations.md) | Channels, surfaces and conversations | D43, D45, D47, D50, D52, D76 and D85 | Accepted |
| [DDR-011](DDR-011-trust-boundary-and-residual-risk.md) | Trust boundary and residual risk | D53 to D58, D60 and D70 to D74 | Accepted |
| [DDR-012](DDR-012-branches-records-and-repositories-in-git.md) | Branches, records and repositories in git | D61, D63, D64, D66, D83 and D84 | Accepted |
| [DDR-013](DDR-013-audiences-who-may-see-what.md) | Audiences: who may see what | D92 to D95 | Accepted |
| [DDR-014](DDR-014-external-systems-during-a-run.md) | External systems during a run | D96 | Accepted |

### The Aidrid project itself

| Record | Topic | Decisions | Status |
| --- | --- | --- | --- |
| [DDR-015](DDR-015-reuse-measurement-and-repo-defaults.md) | Reuse, measurement and repo-defaults | D42, D67, D69 and D75 | Accepted |

## Architecture decision records

None yet.
