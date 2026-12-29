---
title: Trust boundary and residual risk
status: Proposed
created: 2026-12-29
accepted:
supersedes:
superseded_by:
---

# DDR-0011: Trust boundary and residual risk

Covers D53 to D58, D60 and D70 to D74 of [concept 2.1](../concept/vision.md).

## Problem

In Aidrid, text can cause action: a record starts a run, and its result starts the next. Some of that text comes from
outside the team, such as a customer's ticket or a design comment, and may carry instructions meant for an agent. The
AI layer has to work with such text, so it cannot simply be kept out.

## Decision

Text never gives authority; only structured, authenticated fields do. Everything carries a **trust level**, and what
external content reaches is **tainted**. Tainted runs still start, but with fewer capabilities. A scan and a person's
signature make content internal. The risk that a person signs a manipulated draft remains. It is named, limited and
re-assessed.

| # | Decision |
| --- | --- |
| D53 | Authority never comes from content: actions are authorized only by structured, authenticated fields; the dispatcher never reads body text, and the gateway never judges it; agents cannot author as humans |
| D54 | Every interaction and artifact carries a trust level (internal, agent, external); taint propagates along `consumes:` |
| D55 | Acceptance is the sanitization point: a version scanned clean and signed by a human becomes internal; drafts keep their taint |
| D56 | Tainted runs may auto-start but with narrowed capabilities: no secrets, no egress except to their AI service and to named external systems through the outbound proxy (D96), no external writes without a human go-ahead, no governance or budget changes, declared inputs only |
| D57 | Injection scanning (extending v1's scan) runs at every entry point and between runs; `block` quarantines until a human releases, `warn` is flagged; text of a tainted run reaches the next run marked as data |
| D58 | Chat-derived records split into a confirmed summary (internal, read by runs) and quoted evidence (external, read only on explicit need) |
| D60 | The review screen marks tainted drafts and external parts, shows scanner findings first, and labels AI summaries of tainted drafts (extends D47) |
| D70 | A tainted draft touching security-relevant content also needs an isolated sec cross-review and a signature from the sec human or stand-in; part of the baseline, cannot be removed by team policy |
| D71 | Accepted versions run as internal but keep a permanent "derived from external source" marker in their provenance |
| D72 | When injected content is found in truth: quarantine the source, notify owners of derived artifacts, open a corrective change, mark dependants stale |
| D73 | Residual-risk signals are monitored as measures (concept section 2.17); they feed retrospectives, not gates |
| D74 | The residual-risk statement is re-assessed after any incident, at each major version, and when scanning, models or runtime enforcement change |

The maintainer accepted the statement on residual risk on 2026-12-28 and confirmed its rating for concept 2.1 on
2026-12-29: medium for security-relevant work, low to low-medium elsewhere. The statement and the full rating are in
section 2.18 of the concept. In D72, "mark dependants stale" means that a withdrawn source counts as a changed input;
stale itself stays calculated (D20).

## Options turned down

- **Relying on the scan.** A scan finds known patterns, and new wording gets through. In one
  [study](../concept/research/sota-2026-12-28.md), twelve defenses were bypassed, most of them with over 90% success.
  So the structure has to protect, and the scan only helps.
- **Relying on the protection of each agent.** It does not add up to protection across agents. So text from a tainted
  run reaches the next one marked as data.
- **Tainted runs wait for a person.** Most work starts from an outside request, so little would run by itself. They
  start, with fewer capabilities.
- **Taint that never ends.** Nearly everything would be tainted. Acceptance clears it for running, but the origin
  stays on record (D71).
- **Removing the risk completely.** This would mean that agents no longer work with outside input.
- **Using the warning signals as gates.** They feed retrospectives (D73).

## Cost

- The remaining risk is real: a person can sign a manipulated draft.
- Clearing taint through a signature is Aidrid's own choice. In the abstracts that the survey read, no other work does
  this.
- Security-relevant drafts with external content need one more review and one more signature.
- A quarantined item waits until a person releases it.
- The rules need technical enforcement in each runtime, and that is not designed yet (concept OP11). Until then this
  record describes a goal, not a protection. Instructions to an agent are not enough.

## Related

- [Concept](../concept/vision.md), sections 2.15 and 2.18
- [Design principles](../concept/design-principles.md) 6 and 10
- [DDR-0003](DDR-0003-independent-review-a-human-signs.md): the review on which this rests
- [DDR-0014](DDR-0014-external-systems-during-a-run.md): the one way out for a tainted run
