---
title: "Audiences: who may see what"
status: Proposed
created: 2026-12-29
accepted:
supersedes:
superseded_by:
---

# DDR-0013: Audiences: who may see what

Covers D92 to D95 of [concept 2.1](../concept/vision.md).

## Problem

Agents read a lot and write in many places. A weakness found in a public project, a customer's name or an internal
date could end up where outsiders read it, or with an AI service that should not get it. The trust level does not help
here: it says where content comes from, not who may see it.

## Decision

Every place has an **audience**: public, team or restricted. A run reads only what everyone who sees its results may
see. So nobody has to filter what an agent says: what it has not read, it cannot give away. Only a person widens an
audience.

| # | Decision |
| --- | --- |
| D92 | Every place has an audience (public, team, restricted); a run reads only what everyone who sees its results may see; only a person widens an audience |
| D93 | A public project needs a restricted repository; findings relevant to security go there, the holder of sec judges them, and a restricted change fixes what is already in current truth |
| D94 | In a public channel a person releases each reply of an agent; permission in advance is possible, except when an outsider has written in the thread |
| D95 | AI services outside the team are listed with an audience; the dispatcher gives a run only to a provider whose service may see its content |

## Options turned down

- **Filtering what an agent says.** With the rule above there is nothing to filter.
- **A mark on each document.** It can be forgotten. A place always has its audience.
- **Only a short notice about a weakness, without content.** The finding would be lost when the run ends.
- **Encrypted records in the public repository.** The fix would still be visible, and a lost key opens everything
  later.
- **Private records, but the fix in public.** A fix on a public branch shows the weakness as clearly as a report.
- **The private work area of the git host.** On GitHub, automatic checks and other integrations have no access to it,
  so Aidrid could not work there.
- **Agents that reply in public by themselves.** What is said to outsiders counts as the word of the team. A team may
  permit it in advance for a channel, except when an outsider has written in the thread.
- **A technical lock for direct sessions.** Whoever may read a repository can open it with any tool. Only access
  rights really protect it.

## Cost

- A public project needs a second, private repository, and its automatic checks have to run there too.
- Everyone can see that something was withheld, but not what or why.
- A person has to release each reply in a public channel.
- For direct sessions the list of AI services is only a rule for people.
- An agent that does not recognize a weakness can still describe it in public. The scan and the review may notice it,
  but this is not certain.
- What was published by mistake stays published.

## Related

- [Concept](../concept/vision.md), section 2.20
- [How it works](../concept/how-it-works.md), section 6
- [DDR-0011](DDR-0011-trust-boundary-and-residual-risk.md): the trust level, the other half of the question
