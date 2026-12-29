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
three digits, such as `DDR-016-short-name.md`. How a decision is made is in [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Design decision records

They group the decisions of [concept 2.1](../concept/vision.md) by topic and keep the numbers D1 to D99, because the
other documents refer to them. To find one, search this folder for its number, for example `| D37 |`.

**Status.** The maintainer accepted all 15 records on 2026-12-29, after a
[review](reviews/2026-12-29-ddr-001-to-015.md) and with the changes that it led to. If a record and the concept
differ, the record wins.

| Record | Topic | Decisions | Status |
| --- | --- | --- | --- |
| [DDR-001](DDR-001-two-layers-on-one-shared-medium.md) | Two layers on one shared medium | D1 to D6 and D8 | Accepted |
| [DDR-002](DDR-002-changes-runs-and-attempts.md) | Changes, runs and attempts | D9 to D12, D32, D62, D81, D82 and D90 | Accepted |
| [DDR-003](DDR-003-independent-review-a-human-signs.md) | Independent review, a human signs | D7, D13 to D16, D18, D19, D38, D46, D51, D63 and D91 | Accepted |
| [DDR-004](DDR-004-versions-inputs-and-stale.md) | Versions, inputs and stale | D17, D20 to D24 and D48 | Accepted |
| [DDR-005](DDR-005-closing-and-concurrent-changes.md) | Closing and concurrent changes | D25 to D28, D41, D65 and D99 | Accepted |
| [DDR-006](DDR-006-interactions-and-exchange-between-disciplines.md) | Interactions and exchange between disciplines | D29 to D31, D36, D80 and D88 | Accepted |
| [DDR-007](DDR-007-dispatcher-providers-and-configuration.md) | Dispatcher, providers and configuration | D33, D39, D78, D79 and D98 | Accepted |
| [DDR-008](DDR-008-autonomy-escalation-bounds-and-intervention.md) | Autonomy, escalation, bounds and intervention | D34, D35, D37, D59 and D89 | Accepted |
| [DDR-009](DDR-009-disciplines-coordinator-and-business-processes.md) | Disciplines, coordinator and business processes | D40, D68, D77 and D97 | Accepted |
| [DDR-010](DDR-010-channels-surfaces-conversations-and-commands.md) | Channels, surfaces, conversations and commands | D43 to D45, D47, D49, D50, D52, D76 and D85 to D87 | Accepted |
| [DDR-011](DDR-011-trust-boundary-and-residual-risk.md) | Trust boundary and residual risk | D53 to D58, D60 and D70 to D74 | Accepted |
| [DDR-012](DDR-012-branches-records-and-repositories-in-git.md) | Branches, records and repositories in git | D61, D64, D66, D83 and D84 | Accepted |
| [DDR-013](DDR-013-audiences-who-may-see-what.md) | Audiences: who may see what | D92 to D95 | Accepted |
| [DDR-014](DDR-014-external-systems-during-a-run.md) | External systems during a run | D96 | Accepted |
| [DDR-015](DDR-015-reuse-measurement-and-repo-defaults.md) | Reuse, measurement and repo-defaults | D42, D67, D69 and D75 | Accepted |

## Architecture decision records

None yet.
