---
title: Trust boundary and residual risk
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-011: Trust boundary and residual risk

Covers D53 to D58, D60 and D70 to D74 of [concept 2.1](../concept/vision.md).

## Problem

In Aidrid, text can cause action: a record starts a run, and its result starts the next. Some of that text comes from
outside the team, such as a customer's ticket or a design comment, and may carry instructions meant for an agent. The
AI layer has to work with such text, so it cannot simply be kept out.

## Decision

Text never gives authority; only structured, authenticated fields do. Everything carries a **trust level**: internal
(from the team, or accepted), agent (from a run that read nothing external) or external. What external content reaches
is **tainted**. Tainted runs still start, but with fewer capabilities. A scan and a person's signature make a draft
internal; the summary of a conversation becomes internal when a participant confirms it. The risk that a person signs
a manipulated draft remains. It is named, limited and re-assessed.

| # | Decision |
| --- | --- |
| D53 | Authority never comes from content: actions are authorized only by structured, authenticated fields; the dispatcher never reads body text, and the gateway never judges it; agents cannot author as humans |
| D54 | Every interaction and artifact carries a trust level (internal, agent, external); taint propagates along `consumes:` |
| D55 | Acceptance is the sanitization point: a version scanned clean and signed by a human becomes internal; drafts keep their taint |
| D56 | Tainted runs may auto-start but with narrowed capabilities: no secrets, no egress except to their AI service, to named external systems through the outbound proxy, to the open web for a run that has read only public content, and to fetch a known library (D96); no external writes without a human go-ahead, no governance or budget changes, declared inputs only |
| D57 | Injection scanning (extending v1's scan) runs at every entry point and between runs; `block` quarantines until a human releases, `warn` is flagged; text of a tainted run reaches the next run marked as data |
| D58 | Chat-derived records split into a confirmed summary (internal, read by runs) and quoted evidence (external, read only on explicit need) |
| D60 | The review screen marks tainted drafts and external parts, shows scanner findings first, and labels AI summaries of tainted drafts (extends D47) |
| D70 | A tainted draft touching security-relevant content also needs an isolated sec cross-review and a signature from the sec human or stand-in; part of the baseline, cannot be removed by team policy. Tooling recognizes such content by a list of paths and kinds of content in `.aidrid/`; an agent or a person can also mark a draft, but nobody can remove a mark that the list set |
| D71 | Accepted versions run as internal but keep a permanent "derived from external source" marker in their provenance |
| D72 | When injected content is found in truth: quarantine the source, notify owners of derived artifacts, open a corrective change; the dependants become stale |
| D73 | Residual-risk signals are monitored as measures (concept section 2.17); they feed retrospectives, not gates |
| D74 | The residual-risk statement is re-assessed after any incident, at each major version, and when scanning, models or runtime enforcement change |

The maintainer accepted the statement on residual risk on 2026-12-28 and assessed it again on 2026-12-30. For what a
draft says, the rating is medium for security-relevant work and low to low-medium elsewhere. For what a direct session,
or a run that reads existing content, may do with its rights, it is medium to high. The statement and the full rating
are in section 2.18 of the concept. In D72, a withdrawn source counts as a changed input, so what was built on it becomes
stale (D20). In D57, v1 is SpecOrigin, the earlier framework.

## Options turned down

- **Relying on the scan.** A scan finds known patterns, and new wording gets through. In one study (section 5 of the
  [survey](../concept/research/sota-2026-12-28.md)), twelve defenses were bypassed, most of them with over 90%
  success. So the structure has to protect, and the scan only helps.
- **Relying on the protection of each agent.** It does not add up to protection across agents. So text from a tainted
  run reaches the next one marked as data.
- **Tainted runs wait for a person.** Automation would stop there. Such a run mainly writes drafts, and those are
  reviewed anyway. So it starts, with fewer capabilities.
- **Taint that never ends.** Nearly everything would be tainted. Acceptance clears it for running, but the origin
  stays on record (D71).
- **Removing the risk completely.** This would mean that agents no longer work with outside input.
- **Using the residual-risk signals as gates,** such as very fast signatures on large tainted drafts. They feed
  retrospectives and block nothing (D73). The sources record no reason.
- **The agent decides whether its draft touches security.** The run that wrote the draft may be the one that was
  manipulated. So tooling compares it with a list (D70).

## Cost

- The remaining risk is real: a person can sign a manipulated draft.
- Injected text can also act, not only persuade: a direct session keeps the rights of the person (D87), and a run that
  reads existing content is not narrowed (D98). D108 protects the signature, not secrets or other rights.
- Clearing taint through a signature is Aidrid's own choice and, according to the survey, its main residual risk: a
  signed draft counts as internal, so runs that read it are no longer restricted. In the abstracts that the survey
  read, no other work does this.
- A tainted run can do less: it has no secrets, reads only its declared inputs, and needs a person's go-ahead for each
  write outside the medium, such as opening a pull request or posting in a chat.
- The list of security-relevant content has to be kept up to date. What is not on it and nobody marks gets no
  additional review.
- Security-relevant drafts with external content need one more review and one more signature.
- A quarantined item waits until a person releases it.
- The narrowed capabilities (D56) need technical enforcement in each runtime, and that is not designed yet (concept
  OP11). Until then they are a goal, not a protection: instructions to an agent are not enough.

## Related

- [Concept](../concept/vision.md), sections 2.15 and 2.18
- [Design principles](../concept/design-principles.md) 6 and 10
- [DDR-003](DDR-003-independent-review-a-human-signs.md): the review on which this rests
- [DDR-014](DDR-014-external-systems-during-a-run.md): external systems, one of the ways out for a tainted run
- [DDR-013](DDR-013-audiences-who-may-see-what.md): audiences, and the AI services, which are another
- [DDR-008](DDR-008-owning-and-steering-a-change.md): escalation is judged outside the run (D59)
- [DDR-017](DDR-017-how-people-work-with-aidrid.md): direct sessions (D87)

## Amendments

- **2026-12-30, rating of the residual risk:** a row is new for the actions of a direct session and of a run that reads
  existing content, rated medium to high. The other ratings stay. D70 to D74 do not change. Decided by the maintainer.
