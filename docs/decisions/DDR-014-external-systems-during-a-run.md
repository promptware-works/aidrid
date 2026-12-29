---
title: External systems during a run
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-014: External systems during a run

Covers D96 of [concept 2.1](../concept/vision.md).

## Problem

The software that a team builds may talk to other systems, for example a partner's test system, and an agent may have
to try that out. Such a system learns something from every call, and its answer is content from outside. An agent
becomes dangerous when it can read confidential content, reads external content and can send something out (the
[lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)). Here the second is always given, so
the other two need limits.

## Decision

The normal case is no access. A recorded answer in the repository is enough for most work. Where access is needed, the
system is on a list that says which content it may get and whether writing is allowed (only for test systems, where a
repetition does no harm). The request names the system. The run reads only its declared inputs, and only what the
system may see. All calls go through an **outbound proxy**. Nothing that cannot be undone happens during a run.

| # | Decision |
| --- | --- |
| D96 | External systems: normally no access; otherwise only systems on a list whose entries the holder of sec signs, or its stand-in where there is no holder, named in the request, through an outbound proxy that keeps the credentials. Two exceptions need no list: a run that has read only public content may search the open web, and a run may fetch exactly the library file whose version and checksum are fixed in an accepted file. A run with access to an external system is tainted from its start; no effect that cannot be undone during a run |

What an agent may only propose, such as an e-mail or a payment, a person confirms and code carries out once. The
signatures of a list entry are also the go-ahead that D56 asks for when a run writes to a test system. Only runs with
the audience public (DDR-013), which have read nothing that is not public, may search the open web.

## Options turned down

- **Tainted only from the first answer.** Before that, the run would have read freely, and could then carry it out.
- **Access for a whole discipline.** Every run of it would be tainted, also those that need no access.
- **Giving the credentials to the agent.** The run is tainted, and a tainted run gets no secrets (D56). So the proxy
  adds them, and the agent never sees them.
- **Real effects during a run.** A run can be repeated, so an e-mail might be sent twice, and a payment cannot be
  taken back.
- **A list of addresses for the open web.** A search leads anywhere, and the address of a page can carry information
  out.

## Cost

- A new system on the list needs a change with two signatures, one in a solo team; the holder of sec is one of them
  (D39, DDR-007). It can be used only after that change has closed.
- The limits need technical enforcement in each runtime, of which the proxy is one part. It is not designed yet
  (concept OP11). Until then this record describes a goal, not a protection.
- If a system is missing on the list, the run does not start.
- Every run with access is tainted, so its results are handled as external content.
- A tainted run can now send something out, which concept 2.0 did not allow. The residual risk was therefore assessed
  again; the rating stayed, because the run can send only what that system may see anyway (DDR-011).
- In a private project a person has to release the wording of a request before it goes to the open web.
- A system on the list can pass on what it gets. The list limits what this can be, not what happens then.

## Related

- [Concept](../concept/vision.md), section 2.21
- [How it works](../concept/how-it-works.md), section 6, "External systems during a run"
- [DDR-011](DDR-011-trust-boundary-and-residual-risk.md): what a tainted run may do
- [DDR-013](DDR-013-audiences-who-may-see-what.md): audiences
- [DDR-007](DDR-007-dispatcher-providers-and-configuration.md): how the settings are changed (D39)
