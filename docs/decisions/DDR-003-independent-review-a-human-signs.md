---
title: Independent review, a human signs
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-003: Independent review, a human signs

Covers D4, D7, D13 to D16, D18, D19, D38, D46, D51, D91 and D108 of [concept 2.1](../concept/vision.md).

## Problem

Agents produce drafts faster than people can check them, and a draft that looks right may be wrong. One rule has to
say when a draft becomes truth. It must hold in a full team, in a team without an expert for a discipline, and in a
team of one.

## Decision

A human role and its AI counterpart review each other's drafts. Whoever reviews a draft is never the one who wrote it,
and a person signs every acceptance. An AI may write, review and propose anything; it never accepts anything. This
rule is the baseline: a team may make it stricter, never looser. Only the isolated review of a draft that the holder
asked for can be switched off (D91); the holder still reviews and signs.

A team's **coverage map** names for each discipline at most one **holder** and one **stand-in**, who signs when there
is no holder or the holder is absent. An **isolated agent** is a new instance of the same discipline that sees only
the draft, the request and the inputs.

| Draft written by | Reviewed by | Signed by |
| --- | --- | --- |
| AI | the holder of the discipline | the holder |
| AI, asked for by the holder | an isolated agent, then the holder | the holder |
| AI, with the holder missing or absent | an isolated agent, then the stand-in | the stand-in |
| a person who holds the discipline or stands in for it | the AI counterpart | the author |
| any other person | the AI counterpart, then the holder or stand-in | the holder or stand-in |

A draft with external content that touches security also needs a review by an isolated agent of sec and the signature
of its holder or stand-in. This is part of the baseline too (D70, DDR-011).

| # | Decision |
| --- | --- |
| D4 | Human role ↔ AI counterpart is a review relationship |
| D7 | Two zones, working and accepted; review by the human counterpart moves a draft into the accepted zone — in git: D61, D63 |
| D13 | Independent review, a human signs: whoever reviews a draft is never the one who wrote it, and a person signs every acceptance |
| D14 | When a discipline has no human, a stand-in signs after an isolated AI cross-review of the draft (D38) and one round of fixing by the discipline |
| D15 | Human drafts are reviewed by their AI counterpart. An author who holds the discipline or stands in for it resolves the findings and signs; otherwise the holder or stand-in also reviews the draft, and signs |
| D16 | A team coverage map names each discipline's human, at most one holder and at most one stand-in; a discipline with a holder may have a stand-in for absences; a discipline with no human and no stand-in cannot accept anything |
| D18 | Every AI finding gets a disposition before signing: fixed, dismissed with reason, or deferred to a named change |
| D19 | D13 is a baseline; a team review policy may tighten it per discipline, for example to two persons as SLSA's two-party review needs, never loosen it |
| D38 | Every discipline has a review capability; cross-review is an isolated run of the same discipline that sees only the draft, the request and the inputs; its findings go back to the discipline for one round of fixing before the person decides |
| D46 | Sign where you can see: signing, closing and governance changes only on surfaces that show the exact version; the signature binds to that hash |
| D51 | A person may hold several roles; surfaces take roles from the coverage map; every signature records its role (holder, stand-in, owner, deputy, closer, settings approver) |
| D91 | A person may sign a draft they asked for, after an isolated agent review; a team policy may switch this review off or demand a second person |
| D108 | A signature, also one that closes a change or approves settings, counts only with a confirmation by the person that no agent can give, not even with the rights and credentials of a direct session, for example with a hardware key or a separate sign-in in the web view; part of the baseline |

## Options turned down

- **A script or an agent session may accept when a person directs it,** as in BMAD (see the
  [survey](../concept/research/sota-2026-12-28.md)). In Aidrid only a person's signature accepts anything.
- **Two persons for every acceptance,** as SLSA's two-party review demands. In a team of one, nobody could sign
  anything. A team policy can demand it (D19).
- **The name "two parties"** (concept 2.0) or "two reviews". The first sounds like SLSA's rule, which needs two
  persons. The second is wrong: if an agent writes and the holder signs, there is only one review.
- **The person who asked for a draft may not sign it.** A team of one would be blocked, and holders could not give
  work to their own counterpart, which is the normal case.
- **The person who asked for a draft signs it without another review,** as in concept 2.0. Whoever asked tends to see
  what they expected. A team policy may still allow it (D91).
- **The reviewing agent sees the author's plan and own checks.** It would follow the same line of thought and overlook
  the same mistakes.
- **Findings go straight to the stand-in,** as in concept 2.0. A stand-in often does not know the discipline well and
  should not spend attention on what agents can settle. So there is one round of fixing first. Only a finding of high
  severity or relevant to security goes to a person first (D35, DDR-008).
- **Signing in chat.** A chat message does not show the exact version that is signed.
- **One role for everyone who signs in place of the owner,** such as "for the owner". It would hide what D51 is meant to
  show: a deputy acts because someone is absent, a closer because the settings say so, and a settings approver does not
  act for the owner at all.
- **The assistant signs once the person has agreed in the session.** The session has the rights of the person, so
  injected text could make it sign without asking. An instruction to the agent does not prevent that (D108).
- **Every author signs their own draft,** as D15 said until 2026-12-29. Someone could then accept work in a discipline
  that they do not hold, past its holder.

## Cost

- Every accepted artifact needs a person's time. People, not agents, set the pace.
- An isolated review costs one more run and the round of fixing two. So a draft costs up to three more runs when a
  stand-in signs or when the person who signs also asked for it, mostly in small teams.
- A discipline with no holder and no stand-in accepts nothing. Others can build on its drafts, but what they build
  cannot be accepted either, and the change cannot close.
- No second person has to see a draft that a holder or stand-in wrote for their own discipline: an AI reviews it and
  the author signs. So the baseline is not SLSA's two-party review; a team that needs that has to say so in its
  policy.
- Each signature needs one more step outside the session (D108). How this is enforced is open (concept OP11).
- A signature does not prove that someone read carefully. DDR-011 describes the risk that remains.

## Related

- [Concept](../concept/vision.md), sections 2.3, 2.4, 2.6, 2.7, 2.12 and 2.14
- [How it works](../concept/how-it-works.md): HUC-05 and AUC-04
- [Design principles](../concept/design-principles.md) 2 and 11
- [DDR-004](DDR-004-versions-inputs-and-stale.md): what exactly is signed, and when it has to be signed again
- [DDR-008](DDR-008-owning-and-steering-a-change.md): findings that go to a person first
- [DDR-011](DDR-011-trust-boundary-and-residual-risk.md): the additional review for security, and the risk that
  remains
- [DDR-012](DDR-012-branches-records-and-repositories-in-git.md): how a review becomes a merge in git (D63)
- [DDR-016](DDR-016-what-the-customer-decides.md): what a customer may set for reviews

## Amendments

- **2026-12-30, D51:** three roles added. *Deputy*: closes for an absent owner (D89). *Closer*: closes because the
  settings name this role (D26). *Settings approver*: signs a change to `.aidrid/`, which belongs to no discipline
  (D39). Until then a signature knew only holder, stand-in and owner. Decided by the maintainer.
- **2026-12-30, D108:** new. A direct session can sign with the rights of the person, so injected text could forge a
  signature. Decided by the maintainer with the new assessment of the residual risk (DDR-011).
