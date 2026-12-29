# aidrid

**AI-Driven Development: people and AI agents building software together, each discipline with a human role and
an AI counterpart.**

> **Status: concept.** Version 2.1 of the concept was accepted on 2026-12-29. Its decisions are
> [design decision records](docs/decisions/README.md); four of them are proposed after a regrouping.
> There is no code and no release yet.

In Aidrid, every discipline of software development, from requirements to security, has an AI counterpart. People and
agents work on one shared medium, a git repository. Agents draft and review; only a person's signature turns a draft into
accepted work.

**Start here:** [the concept](docs/concept/README.md).

## Parts of this repository

| Folder | Holds | Status |
| --- | --- | --- |
| [docs/concept](docs/concept/README.md) | the concept, use cases, glossary, design principles, survey of related work | accepted |
| [docs/implementation](docs/implementation/README.md) | notes on how it can be built | draft |
| [docs/decisions](docs/decisions/README.md) | decision records: the reasons, the options turned down, the cost | accepted, four proposed |
| [tools/diagrams](tools/diagrams/README.md) | the script that draws the 3D view | in use |

This is a `hybrid` repository (code and agents, equally). There is no prompt part yet. When skills, agents or prompts
are added, this section names their folders, where the promptware rules of repo-defaults apply.

## How this repository works

It follows [repo-defaults](https://github.com/promptware-works/repo-defaults), release v0.6.0, with no exceptions
([repo-defaults.toml](repo-defaults.toml)). Work collects on `develop`; `main` holds released content only. See
[CONTRIBUTING.md](CONTRIBUTING.md), and [AGENTS.md](AGENTS.md) for AI agents.

## Related projects

- [repo-defaults](https://github.com/promptware-works/repo-defaults): working rules for repositories shared by
  people and AI agents
- [promptarch](https://github.com/promptware-works/promptarch): principles for building promptware
- [SpecOrigin](https://github.com/promptware-works/SpecOrigin): an earlier framework by the same maintainer, on which
  Aidrid builds

## Maintainer

D. Maxios ([@dmaxios](https://github.com/dmaxios)) accepts decisions and publishes releases.

## Licences

| Content | Licence |
| --- | --- |
| Text | [CC BY 4.0](LICENSE-docs) |
| Code, including skills, agents and prompts | [Apache-2.0](LICENSE) |

[NOTICE](NOTICE) says which file falls under which licence.
