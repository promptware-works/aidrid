---
title: External systems during a run
status: Proposed
created: 2026-12-29
accepted:
supersedes:
superseded_by:
---

# DDR-0014: External systems during a run

Covers D96 of [concept 2.1](../concept/vision.md).

## Problem

The software that a team builds may talk to other systems, for example a partner's test system, and an agent may have
to try that out. Such a system learns something from every call, and its answer is content from outside. An agent
becomes dangerous when it can read confidential content, reads external content and can send something out. Here the
second is always given, so the other two need limits.

## Decision

The normal case is no access. A recorded answer in the repository is enough for most work. Where access is needed, the
system is on a list, the request names it, and all calls go through an **outbound proxy**. Nothing that cannot be
undone happens during a run.

| # | Decision |
| --- | --- |
| D96 | External systems: normally no access; otherwise only systems on a list whose entries the holder of sec signs, named in the request, through an outbound proxy that keeps the credentials; the run is tainted from its start; no effect that cannot be undone during a run |

What an agent may only propose, such as an e-mail or a payment, a person confirms and code carries out once. Runs that
search the open web have the audience public and have read nothing else.

## Options turned down

- **Tainted only from the first answer.** Before that, the run would have read freely, and could then carry it out.
- **Access for a whole discipline.** Every run of it would be tainted, also those that need no access.
- **Giving the credentials to the agent.** The proxy adds them, and the agent never sees them.
- **Real effects during a run.** A run can be repeated, so an e-mail might be sent twice, and a payment cannot be
  taken back.
- **A list of addresses for the open web.** A search leads anywhere, and the address of a page can carry information
  out.

## Cost

- The holder of sec has to sign each new system on the list.
- Providers that offer access need the proxy. It is not built yet (concept OP11).
- If a system is missing on the list, the run does not start.
- Every run with access is tainted, so its results are handled as external content.
- In a private project a person has to release the wording of a request before it goes to the open web.
- A system on the list can pass on what it gets. The list limits what this can be, not what happens then.

## Related

- [Concept](../concept/vision.md), section 2.21
- [How it works](../concept/how-it-works.md), section 6, "External systems during a run"
- [DDR-0011](DDR-0011-trust-boundary-and-residual-risk.md): what a tainted run may do
- [DDR-0013](DDR-0013-audiences-who-may-see-what.md): audiences
