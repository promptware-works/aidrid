---
title: Independent review, a human signs
status: Proposed
created: 2026-12-29
accepted:
supersedes:
superseded_by:
---

# DDR-0003: Independent review, a human signs

Covers D7, D13 to D16, D18, D19, D38, D46, D51, D63 and D91 of [concept 2.1](../concept/vision.md).

## Problem

Agents produce drafts faster than people can check them, and a draft that looks right may be wrong. One rule has to
say when a draft becomes truth. It must hold in a full team, in a team without an expert for a discipline, and in a
team of one.

## Decision

Whoever reviews a draft is never the one who wrote it, and a person signs every acceptance. An AI may write, review
and propose anything; it never accepts anything. This is the baseline: a team may make it stricter, never looser.

| Draft written by | Reviewed by | Signed by |
| --- | --- | --- |
| AI | the holder of the discipline | the holder |
| AI, asked for by the holder | an isolated agent, then the holder | the holder |
| AI, in a discipline without a holder | an isolated agent, then the stand-in | the stand-in |
| a person | the AI counterpart | the author |

| # | Decision |
| --- | --- |
| D7 | Two zones, working and accepted; review by the human counterpart moves a draft into the accepted zone — in git: D61, D63 |
| D13 | Independent review, a human signs: whoever reviews a draft is never the one who wrote it, and a person signs every acceptance |
| D14 | When a discipline has no human, a stand-in signs after an isolated AI cross-review of the draft (D38) and one round of fixing by the discipline |
| D15 | Human drafts are reviewed by their AI counterpart; the author resolves the findings and signs |
| D16 | A team coverage map names each discipline's human, at most one holder and at most one stand-in; a discipline with a holder may have a stand-in for absences; a discipline with no human and no stand-in cannot accept anything |
| D18 | Every AI finding gets a disposition before signing: fixed, dismissed with reason, or deferred to a named change |
| D19 | D13 is a baseline; a team review policy may tighten it per discipline, for example to two persons as SLSA's two-party review needs, never loosen it |
| D38 | Every discipline has a review capability; cross-review is an isolated run of the same discipline that sees only the draft, the request and the inputs; its findings go back to the discipline for one round of fixing before the person decides |
| D46 | Sign where you can see: signing, closing and governance changes only on surfaces that show the exact version; the signature binds to that hash |
| D51 | A person may hold several roles; surfaces take roles from the coverage map; every signature records its role (counterpart, stand-in, owner) |
| D63 | Review merges the reviewed commit into the change branch unchanged, with a `Reviewed-by:` trailer; the signature record on the records branch is authoritative, a git host approval may produce it |
| D91 | A person may sign a draft they asked for, after an isolated agent review; a team policy may switch this review off or demand a second person |

## Options turned down

- **An agent or a script may accept,** at least for small things. Someone has to answer for the result, and a tool
  cannot do that. A related method, BMAD, allows it; the [survey](../concept/research/sota-2026-12-28.md) names this
  as the difference.
- **Two persons for every acceptance,** as SLSA's two-party review demands. In a team of one, nobody could sign
  anything. A team policy can demand it (D19).
- **The name "two parties"** (concept 2.0) or "two reviews". The first sounds like SLSA's rule, which needs two
  persons. The second is wrong: if an agent writes and the holder signs, there is only one review.
- **The person who asked for a draft may not sign it.** A team of one would be blocked, and holders could not give
  work to their own counterpart, which is the normal case.
- **The person who asked for a draft signs it without another review,** as in concept 2.0. Whoever asked tends to see
  what they expected.
- **The reviewing agent sees the author's plan and own checks.** It would follow the same line of thought and overlook
  the same mistakes.
- **Findings go straight to the stand-in,** as in concept 2.0. A stand-in often does not know the discipline well and
  should not spend attention on what agents can settle. So there is one round of fixing first.
- **Signing in chat.** A chat message does not show the exact version that is signed.

## Cost

- Every accepted artifact needs a person's time. People, not agents, set the pace.
- The round of fixing costs two more runs. If the person who signs also asked for the draft, it is up to three more,
  mostly in small teams.
- A discipline with no holder and no stand-in accepts nothing, and work that depends on it waits.
- The baseline is not SLSA's two-party review. A team that needs it has to say so in its policy.
- A signature does not prove that someone read carefully. DDR-0011 describes the risk that remains.

## Related

- [Concept](../concept/vision.md), sections 2.6, 2.7 and 2.12
- [How it works](../concept/how-it-works.md): HUC-05 and AUC-04
- [Design principles](../concept/design-principles.md) 2 and 11
- [DDR-0004](DDR-0004-versions-inputs-and-stale.md): what exactly is signed, and when it has to be signed again
