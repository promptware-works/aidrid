# Aidrid — concept 2.1

**Aidrid** (AI-Driven Development) is a concept for AI-supported software development across the whole SDLC. It builds
on [SpecOrigin](https://github.com/promptware-works/SpecOrigin), an earlier framework by the same maintainer (called v1
here), but it is a new concept, not a rename: it uses what we have learned since about how AI and people actually work
together on software.

- Status: version 2.1, accepted by the maintainer on 2026-12-29. It replaces version 2.0 of 2026-12-28. Nothing here is
  binding until it becomes a design decision record (DDR); later amendments are dated.
- How it plays out, with use cases and figures: [how it works](how-it-works.md). Terms: [glossary](glossary.md). How it
  is built: [implementation](../implementation/README.md).
- Open points: section 5.

## 1. The model in one paragraph

Software is built by two layers working side by side. In the **human layer**, roles such as pm, re, uxui, arch, dev, qa
and sec communicate through the channels of an **Exchange Space**. In the **AI layer**, agents, skills, plugins and
clusters for the same disciplines interact through a **Routing Space**. Both spaces work on **one shared medium**.
Every discipline has an AI counterpart. A human role may be missing, but where one is present it **reviews** the output
of its AI counterpart. Work is organized in **changes**; agents trigger each other automatically through the medium,
and **review** by a human is the point where anything becomes truth.

![Aidrid two-layer model, 3D view: the human layer with the channels of the Exchange Space above, the AI layer with the Routing Space below, each AI counterpart directly below its human role, and between them the exchange gateway and the source of truth](figures/vision-3d.png)

**Technical processes and business processes.** This concept describes how Aidrid operates: the technical processes,
which are the same for every customer. How a customer works, for example with an intake or a security approval, is a
business process. It is built from the technical ones, through the settings in `.aidrid/` and the skills of the
disciplines, and it adds no mechanism. The test: if another customer would do it differently, it is business. The
baseline (D19) belongs to the technical side.

**How Aidrid differs from its neighbours.** [AI-DLC](https://github.com/awslabs/aidlc-workflows) also has agents per
discipline, human approval gates and a deterministic engine. There a sequence of stages drives the work; in Aidrid the
interactions between disciplines do, and a coverage map says who signs.
[BMAD](https://github.com/bmad-code-org/BMAD-METHOD) maps human roles to agents too. There a script or an agent session
directed by a person can mark work as done; in Aidrid only a person's signature accepts anything. Sources and details:
[survey of related work](research/sota-2026-12-28.md).

## 2. Elements

### 2.1 Human layer and Exchange Space

The human layer is made of roles and responsibilities. The Exchange Space reflects how these roles communicate with
each other during the whole development process: handoffs, clarifications, decisions and reviews. Roles do not talk to
each other point to point; they communicate through the Exchange Space.

The Exchange Space consists of **channels**: tickets (for example GitHub Issues, Jira), chat (Slack, Teams), wiki
(Confluence) and others. Channels carry conversation; truth stays in the medium. A ticket is a view of a record, not
the record. The AI layer reads and writes the channels through one component, the **exchange gateway**, with one
adapter per channel. The gateway carries messages, scans what comes in and posts what checked code allows; it makes no
judgments (section 2.14).

Any human role may be absent. A small team might have no uxui expert or no dedicated sec engineer.

### 2.2 AI layer and Routing Space

The AI layer is made of agents, skills, plugins and clusters. The Routing Space lets them interact with each other in
the same way the Exchange Space works for humans. It is internal to the AI layer, and it is a *blackboard*: the
counterparts work on the shared medium, and the dispatcher, as its control component, decides which run starts next
(section 2.11).

The AI layer **always covers every discipline**. If a discipline exists in the model, an AI counterpart exists for it,
whether or not a human holds that role.

### 2.3 Counterparts and review

Each discipline appears once in each layer. The link between a human role and its AI counterpart is a **review
relationship**: the human role reviews the output of its counterpart.

| | Human layer | AI layer |
| --- | --- | --- |
| Completeness | partial, any role may be absent | complete, every discipline covered |
| Communicates via | Exchange Space | Routing Space |
| Relation to counterpart | reviews and signs its drafts | reviews the human's drafts (section 2.6) |

### 2.4 One shared medium

The Exchange Space and the Routing Space share one medium. What a human exchanges and what an agent routes rest on the
same material.

**Where it lives.** The repository is the source of truth (docs-as-code). Some artifacts naturally live in other tools,
such as designs in Figma or tickets in an issue tracker. The medium records those as a link plus a snapshot or hash, so
a review can always say what exactly was reviewed.

**What it holds.** Four kinds of content:

| Kind | Examples |
| --- | --- |
| Accepted artifacts | requirements, designs, architecture decisions, test plans, security findings |
| Work in progress | drafts and intermediate outputs before review |
| Interactions | questions, requests, handoffs and clarifications between roles, as records that reference artifacts |
| Review records | who reviewed which counterpart output, the verdict, comments |

**Two zones.** A *working zone* and an *accepted zone*. An AI draft starts in the working zone. It moves to the
accepted zone when its human counterpart reviews and accepts it. So review is the act that turns a draft into truth.
Humans can see the working zone, which lets them follow work in progress and step in early. In git, the working zone is
a set of working branches and the accepted zone is the change branch (section 2.16). Interactions and review records
live beside the product, on records branches.

**Structure.** The medium is organized by **change** (a feature or unit of work). Within a change, every artifact
records its owning discipline. When a change closes, its accepted results are consolidated into long-lived **current**
truth per discipline. A project can have several repositories (section 2.16).

```text
main                         ← released states only (DEF-004)
develop                      ← collecting branch: current/ truth per discipline (re/ uxui/ arch/ sec/ ...),
│                              and .aidrid/, the project configuration
└─ change/CH-042             ← accepted zone: reviewed changes to current/
   ├─ work/CH-042/ana        ← working branch of a person
   ├─ work/CH-042/ai-re      ← working branch of an AI counterpart
   └─ run/CH-042/R-17/a1     ← one attempt of a run; becomes the counterpart's working branch

records/CH-042               ← records of the change: interactions, reviews, signatures
records/unassigned           ← records that belong to no change yet
records/closed               ← records of all closed changes; never merged into develop
```

*Branch names are illustrative; the mapping itself is decided in section 2.16. Working branches cannot sit below
`change/CH-042/`, because git does not allow a branch name that is also a folder of other branch names.*

### 2.5 Changes and runs

A **change** is the unit of work that the disciplines collaborate on, such as a feature. It lives for days or weeks. A
**run** is one plan → execute cycle of the AI layer, as in SpecOrigin v1, by a fresh instance of the discipline's
agent, and is sealed when it finishes. The instance ends with the run; what later work needs is in the medium. Whether
a human approves the plan first depends on the change's autonomy mode (D34).

- **A change holds many runs.** Over its life a change collects runs from many disciplines, for example re
  requirements, then uxui flows, then a second requirements run after feedback. Each run belongs to at most one change.
- **Runs stay sealed; the change references them.** An AI output never leaves its run while it is a draft. The change's
  working zone points to it by run id and content hash. Human drafts have no run, so they are stored directly in the
  change's working zone. In git, a run's sealed output is a commit, with its run-lock, on the branch of its attempt,
  which then becomes the counterpart's working branch; the reference is that commit.
- **Review accepts one exact version.** When a reviewer accepts a draft, that version is copied byte for byte into the
  change's accepted zone. This keeps v1's rule that accepted bytes equal attested bytes. In git, the reviewed commit is
  merged into the change branch with its contents unchanged. Reviewing "the latest draft" is not possible; a review
  always names the version it saw.
- **Loose runs are allowed but cannot be accepted directly.** The AI layer may run outside any change, for exploration
  or a standalone skill. Its outputs reach the accepted zone only after the run is attached to a change and reviewed
  there.
- **Humans open changes; AI can propose them.** Any human role can open a change, also by marking a ticket for Aidrid.
  An AI agent can propose one, for example when the sec agent finds a vulnerability, and a human confirms it. A
  proposal is an interaction record.
- **A run on a request does only what the request asks.** What it notices beside it, it reports as an escalation, a
  request, a proposal or a line in its result. It may propose only a few new changes (starting value three). It writes
  on the branch of its attempt and its records, and nothing else.
- **Every run on a request ends with one of four outcomes:** *done*, *waits* (for a person, a discipline or an external
  system), *unfinished* (its own budget is used up) or *declined*. The outcome is a field, because the dispatcher reads
  no text.
- **A lost run is repeated safely.** Each attempt has a branch of its own and hands in all its records with its
  completion in one commit, so it has done either everything or nothing. The completion that is first in the medium
  counts. After a limit on attempts (starting value three) the change owner gets a notice.
- **An existing code base starts as `inherited`.** What is on `develop` when the project is connected is valid as an
  input but marked as never reviewed. The mark goes away piece by piece, as changes touch and review it.

```text
run-03 (arch) ──┐
run-04 (re)  ───┼─→ CH-042 working ──review──→ CH-042 accepted ──close──→ current/
human draft ────┘     (references)              (byte copies)        (consolidation, 2.9)
```

### 2.6 Review and acceptance

One rule decides what must happen before a draft becomes truth:

> **Independent review, a human signs.** Whoever reviews a draft is never the one who wrote it,
> and a person signs every acceptance.

| Draft written by | Human role for the discipline | Independent review | Who signs |
| --- | --- | --- | --- |
| AI | present | human counterpart reviews | the human counterpart |
| AI, asked for by the person who signs | present | an isolated AI cross-review first (D38), then the human counterpart | the human counterpart |
| AI | absent | an isolated AI cross-review first (D38) | a human stand-in from the coverage map |
| Human | (the author) | AI counterpart reviews | the human author |

- **Review runs both ways.** Humans review their AI counterpart's drafts, and AI counterparts review human drafts. With
  a human author, the AI review produces findings; the author addresses them and then signs. The review record shows
  each finding and how it was resolved.
- **The person who asked for a draft may sign it,** but an isolated agent reviews it first, because whoever asked tends
  to see what they expected. The signature record says that the same person asked and signed. A team policy may switch
  this review off for a discipline, or demand a second person instead.
- **One round of fixing before the person.** When an agent wrote the draft and an agent reviews it, the findings go
  back to the discipline once. The person then gets the improved version with all findings and their history. Findings
  of high severity and findings relevant to security go to a person first (D35).
- **SLSA's two-party review is something else.** It needs two trusted persons. An AI review and one human signature do
  not meet it; a team policy can demand two people (D19).
- **Stand-ins come from a team coverage map.** The map is declared once per project and names, for every discipline, at
  most one human who holds it and at most one who covers it as stand-in, for example `uxui → dev (stand-in)`. A
  discipline with a holder may have a stand-in too, for absences. The stand-in usually lacks that discipline's
  expertise, so an isolated AI cross-review (D38) goes first, and the stand-in decides with those findings in hand.
- **A gap in the coverage map blocks acceptance.** This follows from the rule: if a discipline has no human and no
  stand-in, nobody can sign, so its drafts stay in the working zone. The gap is visible in the map rather than hidden
  in individual changes.

### 2.7 Review weight

A review is a gate for acceptance: nothing becomes truth without a human signature (D7, D13). Four rules settle what
else a review decides.

- **Build on drafts, accept in order.** Downstream work may start from drafts, so disciplines can work in parallel. An
  artifact can be accepted only once every input it consumed is accepted, in the exact version it read. For example,
  arch may draft a decision from draft requirements, but cannot get that decision accepted until those requirements
  are.
- **Every finding gets a disposition.** Before signing, each AI finding is marked *fixed*, *dismissed* (with a reason)
  or *deferred* (with a link to the change that will handle it). The human still decides; the record shows how.
- **The baseline can be tightened, never loosened.** The rule "independent review, a human signs" (D13) is the minimum
  everywhere. A team review policy may raise it per discipline, for example two human signatures for sec, but cannot go
  below it.
- **A changed input makes downstream acceptances stale.** When an accepted artifact gets a new accepted version,
  everything accepted on top of the old version stays in place but is *stale*. Stale is calculated from the versions,
  not stored, so it cannot be forgotten. The discipline's agent checks each stale artifact against the difference and
  either says "still holds", with a reason, or drafts a new version. A person signs in both cases, before the change
  can close. It goes one step at a time: only what used the changed input directly is stale. The change that altered an
  input carries the consequences, also for artifacts of earlier changes. Detection reuses v1's source fingerprints.

```text
F1  missing error state     fixed
F2  contrast below AA       dismissed: brand colour, confirmed by pm
F3  no offline flow         deferred → CH-051
```

### 2.8 Version identity

Every artifact needs an exact version, a known author and known inputs. Without them a review cannot name what it saw
(D10), acceptance cannot follow input order (D17), and nothing can go stale (D20).

| Artifact | Version | Provenance | Inputs |
| --- | --- | --- | --- |
| AI output | content hash in a sealed run | run-lock | `consumes:` + fingerprints, recorded by the run |
| Human draft in the repo | git content hash | git commit (author, sha) | `consumes:` in frontmatter, declared by the author, pinned by tooling |
| External item (Figma, tracker) | hash of a snapshot captured at review | snapshot record (link, tool version, capture time) | `consumes:` in the snapshot record, declared like a human draft |

- **External items are accepted as snapshots.** While in progress, a draft in an external tool may be just a link in
  the working zone. When it is reviewed, an export (image, PDF, JSON, ticket text) is captured into the repo with its
  hash. That snapshot is what is reviewed and accepted, so accepted bytes still equal attested bytes. The link stays
  for navigation.
- **The accepted snapshot stays truth when the tool moves on.** A drift check compares the tool with the snapshot, for
  example when work is planned and before a change closes. If the item has changed, a new draft appears in the working
  zone for review. Downstream artifacts become stale only when that new draft is accepted (D20), not on every edit in
  the tool.
- **Human drafts declare their inputs; tooling pins the versions.** The author lists inputs by name in the draft's
  frontmatter, in the same `consumes:` shape skills use. Tooling pins each one to the exact version current at commit.
  The AI counterpart's review (D15) flags inputs that were used but not declared, as findings that need a disposition
  (D18).
- **A git commit is a human draft's provenance.** The commit holding the draft records who wrote which version. A team
  policy may tighten this to signed commits (D19).

```text
current/uxui/login-flow/          (on change/CH-042, after review)
  snapshot.png     sha256 9be1…
  source.yaml      link: figma://…/frame/42
                   tool_version: 1187
                   captured: 2026-12-27
                   consumes:
                     - re/requirements      # pinned → a41c…
```

*External items declare their inputs in the snapshot record, the same way human drafts do (D23).*

### 2.9 Closing a change

- **A change holds deltas, not copies.** For long-lived truth, a change records only what it adds, modifies or removes,
  relative to the version of `current/` it started from (its *base*). Reviews focus on what actually changed. In git,
  the delta is the change branch's diff against its base on the collecting branch; for structured artifacts the review
  screen renders it as items added, modified and removed.
- **Truth updates all at once, at close.** A change's accepted deltas reach `current/` in one step when the change
  closes. `current/` never holds half a feature. With several repositories this holds for each repository; in between,
  the change shows as partly closed (section 2.16). The change's owner (D32) closes it; closing is consent-gated, like
  v1's promote. If the owner is absent, a deputy named at the opening steps in, or a role named in the settings takes
  over (D89).
- **Closing has a gate.** A change can close only when every artifact is accepted (D7), none is stale (D20), every
  finding has a disposition (D18), no question, request or proposal is unresolved (D29), it is not paused (D89), and
  every change that must close before it is closed (D99).
- **A clean merge needs no new review; a judgment merge does.** If a delta applies cleanly to `current/`, the result is
  derived from reviewed parts and is not reviewed again, in the same way v1's promote copies without transformation. If
  applying needs judgment (prose to rewrite, overlapping edits), an AI drafts the merged version and the discipline's
  human signs it (D13). Tooling decides which case applies: in git, a merge without conflicts is clean; a conflict
  takes the judgment path. In both cases the automatic checks of the project run again, because a clean merge shows
  only that the texts fit together.
- **Concurrent changes rebase.** Each change records its base. The first change to close updates `current/`. Any other
  open change moves to the new base: in git, the collecting branch is merged into the change branch (D65), at once if
  something changed there that it alters or builds on, otherwise at the latest before it closes. Its affected artifacts
  are then stale (D20). An AI drafts any conflict resolution and a human re-signs. Only one close at a time reaches the
  collecting branch.
- **Overlaps are flagged early.** There are three kinds: both changes alter the same item; one alters what the other
  builds on; or both work on the same topic with nothing in common that can be compared. The dispatcher finds the first
  two by comparing versions, the coordinator estimates the third. Both owners get one notice, and nothing stops. They
  can go on, set an order in which the changes close, move a part, or join the changes.
- **A change can be abandoned.** The owner gives a reason; nothing reaches current truth, the branches are archived,
  and the records are kept like those of any other change.
- **Artifacts without items change by replacement.** A design snapshot, a diagram or free prose has no items to add or
  remove. Its delta is a whole replacement (`MODIFIED: entire artifact`). When two open changes replace the same
  artifact, the merge always takes the judgment path (D27, D41).
- **A closed change stays as history.** Its records merge into `records/closed`, and its deltas are in the history of
  the collecting branch. Together they show how `current/` came to be.

```text
review rendering of change/CH-042 vs develop (base a41c…), current/re/requirements.md
  ADDED     REQ-31 login with passkey
  MODIFIED  REQ-07 session timeout 30 → 15 min
  REMOVED   REQ-12 password hint

CH-042  base a41c ── closes ──→ current/re/requirements = 5e70
CH-043  base a41c ── stale (input changed) ── rebase onto 5e70 ── re-sign ── close
```

### 2.10 Interactions and ownership

Interactions are the records of roles talking to each other. There are five kinds:

| Kind | Purpose | Created by | Resolved when |
| --- | --- | --- | --- |
| question | asks for information | any role, either layer | answered |
| request | asks a role to produce or change an artifact (a handoff) | any role, either layer | done, declined, superseded or withdrawn |
| proposal | suggests opening a change or changing scope | any role, either layer | a human confirms or declines |
| decision | records an agreement between roles | humans (AI may draft) | recorded, with participants |
| notice | reports stale, drift, overlap, a coverage gap, a bound reached, a loosened policy or a compromised source | tooling | acknowledged |

- **Open interactions block close.** An unresolved question, request or proposal keeps its change from closing. Notices
  do not block; what they report is already covered by the close gate (D26), or concerns the running of a change rather
  than its truth.
- **Conversation stays where it happened; outcomes enter the medium.** Chat threads and meetings are not copied in.
  Their outcome is recorded as an interaction (a decision, an answered question, a request) with a link to the source.
  An AI may draft the record from the conversation; a participant confirms it.
- **Agents of different disciplines exchange only through records.** A *request* asks for work, a *question* asks for
  information. Both are asynchronous: the asking run writes all its questions at once, commits what it has and ends,
  and a new run goes on when the answers are there. Only helpers of the same discipline stay inside a run. A
  clarification ends in an answer that cites an artifact, in an amended draft that is reviewed, or in an escalation;
  two agents never settle a gap between themselves.
- **Most questions do not block.** The run goes on with an assumption, stated in the draft and in the question, and the
  change cannot close while the question is open. A question blocks only at an escalation point, or when a wrong
  assumption would waste the work that follows. If nobody answers a blocking question, a reminder follows, then the
  stand-in is asked as well, then the change owner is told. Silence is never an answer.
- **A conversation leaves no record; its confirmed outcome does.** This holds for people among themselves and for a
  person talking to an agent (section 2.14).
- **Interactions without a change** wait on `records/unassigned`, until the coordinator attaches them to a change or
  proposes one. They end as attached or declined.
- **Every change has exactly one human owner.** The owner is the human who opened the change, or, for an AI proposal,
  the human who confirmed it. Ownership can be handed to another human; the handover is recorded as a decision. The
  owner names a deputy for absences.
- **People can intervene in five ways.** Each is an exact action with a record and a reason, never inferred from text:

  | Action | Effect | Who |
  | --- | --- | --- |
  | pause a change | no new runs on requests; running ones finish; people and conversations go on | any team member; only the owner resumes |
  | replace a request | its runs are cancelled; a new request supersedes it | who made it, the holder of the discipline, the owner |
  | take over a request | its runs are cancelled; the person does the work | a person who wants to do it |
  | withdraw a request | its runs are cancelled; nothing replaces it | as for replace |
  | abandon a change | all its runs are cancelled; nothing reaches current truth | the owner |

How other decisions map onto these kinds:

| Earlier decision | Interaction |
| --- | --- |
| D12 AI proposes a change | proposal |
| D16 discipline without human or stand-in | notice (coverage gap) |
| D18 finding deferred to another change | request in the named change |
| D20 an input changed | notice (stale), with the difference |
| D22 external tool drifted | notice, plus a new draft |
| D28 two open changes overlap | notice (overlap) |
| D37 a bound is reached | notice to the owner |
| D39 a policy is loosened | notice to every human |
| D72 injected content found in truth | notice to owners of derived artifacts |

*A deferred finding becomes a request in the target change, so that change cannot close until it is handled (D29).*

### 2.11 Routing Space

- **Routing runs through the medium.** A request or question addressed to a discipline (D29) is the routing signal. The
  **dispatcher**, with no planning logic of its own, starts a run of that discipline's agent. The run writes its draft
  into the change and marks the request done. Only the dispatcher starts an agent of another discipline; no run does.
  Inside a run, v1's orchestration applies to helpers of the same discipline.
- **The dispatcher has three parts.** The *request handler* reads the interaction records and decides whether the work
  may start: mode, bounds, demanded inputs, escalations, audience. The *run queue* keeps the runs in order of priority,
  first the change's, then the task's within it. The *run handler* gives each run to an agent provider and follows it
  until it ends.
- **Providers fetch their runs.** An agent provider is one of Aidrid's own runtimes. It claims a run and starts a fresh
  instance for it; the dispatcher never pushes. The **provider map** says which provider may run which discipline, with
  which models and capabilities. A lost provider loses no work: another one takes over the run.

![Components of Aidrid in one repository: people and channels, exchange gateway, dispatcher with request handler, run queue and run handler, agent providers, the control repository with the provider map, and the project repository with records branches and product branches](figures/concept-2a-components-one-repo.png)

- **Two places for configuration.** What belongs to the project is in `.aidrid/`, in the product branches: coverage
  map, team policies, disciplines, budgets, escalation points, channels, services. Aidrid reads it from the collecting
  branch only, so a change cannot loosen its own rules. What belongs to the platform, such as the provider map, is in
  the platform's **control repository**, never in a project repository. For now each project has its own installation.
- **Interactions are addressed to a discipline.** The AI counterpart answers by default, and its human counterpart sees
  the exchange (and reviews any resulting draft, D4). A sender may address the human explicitly, and the AI escalates
  to its human when judgment is needed.
- **Each change has its own routing state:** queue, priorities, mode, budget and bounds. It is opened mechanically when
  a person opens the change, with only the dispatcher and the coordinator; runs of other disciplines start on demand.
- **Each change has an autonomy mode.** The owner chooses one of three:

  | Mode | Runs start | Default |
  | --- | --- | --- |
  | auto | without plan approval, including runs triggered by another agent's request, within the change's bounds | yes |
  | approve | after a human approves the run's plan (v1's PLAN & APPROVE); the planning run ends, and a new run goes on with the approved plan | |
  | manual | only when a human starts them; agent requests wait in the change | |

  A team policy may set a stricter minimum mode per discipline (the D19 pattern), for example `sec: approve`. Whatever
  the mode, runs only write drafts, and code reaches the product only through governed integration (PRs).
- **Escalation points pause automation in every mode.** At an escalation point the affected chain pauses, meaning the
  request and everything that comes from it, and a blocking question or proposal goes to a person. The chain resumes by
  itself when it is answered. Baseline escalation points: a high-severity finding and an answer that needs human
  judgment (to the discipline's human or stand-in), a security-relevant finding (to the holder of sec), a scope change
  and a conflict between disciplines (to the change owner). A team policy may add more. Escalation is an early warning,
  not a gate: if an AI misjudges severity, review (D13, D18) still catches it before anything becomes truth.
- **Bounds stop runaway chains.** Each change has a budget that the owner sets and can raise. The dispatcher sets the
  budget of a run aside before the run starts, so the change cannot be overspent. A chain of agent-triggered runs is
  capped in length, and the rounds between two disciplines are limited (starting values ten and three). Going back from
  a question to its asker is no cycle. Hitting a bound pauses the chain and sends a notice to the owner; a used-up
  budget pauses all new runs of the change. Nothing stops silently.

```text
CH-042 (mode: auto)
  request  re → uxui  "flows for REQ-31"
     │
  dispatcher ── checks, queues R-06 (uxui)     chain 1/10, budget 18%
     │
  a provider claims R-06, a fresh instance drafts the flows → request done
     │
  finding F2 high severity ── escalation ── chain paused → question to human uxui
```

### 2.12 Cross-review and governance

- **Every discipline has a review capability.** It serves two purposes: the AI counterpart's review of human drafts
  (D15), and the cross-review for disciplines without a human (D14), for drafts that the person who signs asked for
  (D91), or for tainted security-relevant drafts (D70).
- **Cross-review is an isolated run of the same discipline.** The cross-review comes from a separate run of the same
  discipline's review capability, so the expertise is right. It sees only the draft, the request and the declared
  inputs, never the authoring run's reasoning, so it judges the result rather than repeating the author's path. A
  review says what was checked and what was not; "no findings" is not an approval. A team policy may require a
  different model for cross-reviews.
- **Governance artifacts are changed only through a change.** The coverage map, the review policy, the minimum autonomy
  modes, the escalation points and the lists of channels, AI services and external systems live in `.aidrid/`. They
  change like any other truth, through a change, but need two human signatures; a team with only one human signs alone.
  The other settings in `.aidrid/`, such as budgets and waiting times, need one signature. A change that loosens a
  policy (while staying above the baseline) also sends a notice to every human in the team. The first version is an
  exception, because no coverage map exists yet: whoever may merge into the collecting branch on the git host approves
  it.

### 2.13 Disciplines

- **The discipline set is a catalog.** A discipline exists in a project only when it has an AI counterpart (D3) and an
  entry in the coverage map (D16). Adding one means providing both.
- **The baseline is seven disciplines and the coordinator.** The seven are pm, re, uxui, arch, dev, qa and sec,
  matching v1's scopes. v1's `integration` scope is not a discipline in Aidrid; it is the governed delivery mechanism
  every discipline uses.
- **The coordinator is a discipline of its own,** one per project, because it must see across changes. It receives
  whatever has no other addressee, attaches it to a change or proposes one, proposes priorities and looks for overlaps.
  It judges, but only drafts and proposes; the change owner decides and covers its human role within the change. Across
  changes, the settings name who covers it (default: pm). People may also assign work to a discipline directly; the
  coordinator is informed.
- **Further disciplines follow later.** The concept is designed for many disciplines; the baseline is where it starts.
  Candidates such as operations (SRE, release), data, ML, compliance and technical writing are added through the
  catalog rule when needed, without changing the model.
- **External stakeholders are not disciplines.** Customers, sponsors and users take part through interactions recorded
  by a human role, usually pm (D30).

### 2.14 Human-facing surface

The Exchange Space needs surfaces where people actually work. A developer lives in the IDE; a pm or uxui expert may
never open git. The design rests on one principle: **one medium, many surfaces.**

- **Surfaces hold no state of their own.** The repo is the only truth (D5). A surface is a view of the medium plus a
  way to write to it. Every human write, whatever the surface, becomes a commit attributed to that person (D24), with
  the surface noted in the commit metadata. Surfaces can therefore be added or replaced without touching the model.
- **The personal inbox is everyone's entry point.** Each human gets an inbox derived from the medium: what needs
  *them*, across all changes. It is computed, never stored. It lists, in this order:
  1. blocking escalations (D35);
  2. reviews to sign that other work is waiting on (input order, D17);
  3. other reviews to sign, as counterpart or stand-in (D4, D14);
  4. questions and requests addressed to them, proposals to confirm (D29, D36);
  5. for changes they own: the close-gate status and notices (D26, D29).
- **Surface families, chosen by how people work:**

  | Action | Assistant in IDE/CLI | Web view | Chat and meetings |
  | --- | --- | --- | --- |
  | Inbox, changes, artifacts | full | full | summaries with links |
  | Write a draft | yes (files in the repo) | yes (prose; external tools via snapshot, D21) | no |
  | Answer a question, handle a request | yes | yes | yes, recorded after confirmation (D30) |
  | Confirm a proposal or decision, acknowledge a notice, approve a run plan | yes | yes | yes, when the full content fits in the message; otherwise a link |
  | Sign a review | yes | yes | no, a link |
  | Pause a change | yes | yes | yes |
  | Open, resume, close or abandon a change, set its mode or owner; replace, take over or withdraw a request; change governance | yes | yes | no, a link; opening is possible only as a proposal |

  The **assistant in IDE/CLI** extends v1's commands inside the team's AI coding assistant and suits dev, arch, qa and
  sec. The **web view** suits pm, uxui and anyone who wants the overview; external stakeholders get read-only access to
  it (D40). **Chat and meetings** are where people already talk; they carry conversations, notifications and quick
  answers, never truth. A **ticket system** is a channel like chat, with one addition: a ticket that a team member
  marks for Aidrid opens a change or adds a request to one. In a public repository an outsider's ticket starts nothing
  until a team member marks it.
- **Three paths, one door.** A person reaches the AI layer through a channel, in a direct session or through the inbox.
  Talking has no effect on any path. What counts is the door to the medium, and it is the same for all: a record or a
  draft with an identified person as its author.

![The three paths from a person to the AI layer: channel through the exchange gateway, direct session, and inbox, all ending in the shared medium](figures/concept-5d-huc-03-paths.png)

- **A conversation changes nothing; only its confirmed outcome does.** One thread is one conversation, and the whole
  conversation is one run, which waits between messages. The agent reads the medium and replies, but writes no draft
  and starts nobody. If something should follow, it drafts the record and the person confirms it. Free text in the
  thread of a discipline goes to that discipline, anything else to the coordinator. The dispatcher starts the run; the
  gateway passes the messages on.
- **A command operates the system.** It is a button or a fixed word that the gateway recognizes by exact match, without
  an agent. There are seven: `answer`, `confirm`, `decline`, `pause`, `request`, `status` and `help`. They work also
  when no agent is available or the budget is used up.
- **A direct session is the person's assistant,** loaded with the skills of a discipline. The person starts it, in a
  change or stand-alone, and always gets a new instance. It has the rights of the person and is not the AI counterpart,
  so what it helps to write is the person's draft, which the counterpart reviews. Nobody can talk to a run that is
  working on a request.
- **An agent never starts by talking.** It starts with a record: a question, a proposal or a draft. The gateway
  delivers it to the channel that the person prefers, in one thread per discipline and change, under the discipline's
  agent identity.
- **Sign where you can see.** Signing a review, closing a change and changing governance are allowed only on a surface
  that shows the exact version being signed. Chat can link to that view but cannot sign. A signature is bound to the
  version hash on screen (D10).
- **The review screen shows what the decision needs.** In this order: the delta, not the whole artifact (D25); its
  inputs and whether each is accepted (D17); the AI findings with disposition controls (D18); why it is stale, if it is
  (D20); its provenance, meaning the run, commit or snapshot (D21–D24). An AI-prepared summary sits on top; the delta
  stays the thing being signed. For a tainted draft, scanner findings and taint marks come before everything else
  (D60).
- **Humans draft where they already work.** Drafts can be markdown in the IDE, prose in the web view, or work in
  external tools that is captured as a snapshot at review (D21). Surfaces pre-fill the `consumes:` declaration from
  what the author opened or linked; the author confirms it (refines D23).
- **Human attention is the scarcest resource.** The AI layer can produce more than people can read, so surfaces protect
  attention. The inbox is pull by default. Only blocking questions and escalations and reviews other work is waiting on
  are pushed, through chat. Everything else arrives as a batched digest, grouped by change.
- **The surface assistant drafts; the human commits.** Each surface may have an assistant that explains, summarizes and
  drafts answers. It acts *for the human*, in the human layer, and is not the discipline's AI counterpart, also when it
  uses that discipline's skills in a direct session. It never signs and never answers on a person's behalf without
  their confirmation.
- **One person, several roles.** A person may hold several roles, and in a solo team holds all of them. Surfaces know a
  person's roles from the coverage map (D16). Every signature records the role it was given in: counterpart, stand-in
  or owner.
- **Phasing.** First, the assistant in IDE/CLI (extending v1) plus chat notifications. Meanwhile the git host's web UI
  (rendered markdown, comments) serves as an interim web view. A dedicated web view comes after.

```text
          Assistant (IDE/CLI)     Web view          Chat / meetings
          dev arch qa sec         pm uxui all       everyone
                │                    │                    │ answers, confirmations,
                │ full               │ full               │ notifications — no signing
                └──────────┬─────────┴──────────┬─────────┘
                    personal inbox (derived)    │
                           │                    │
                 every write = a commit by the person
                           ▼
                    shared medium (repo)
```

### 2.15 Trust boundary

In `auto` mode, text can cause action: an interaction starts a run, the run reads more text, and its output starts the
next run. Some of that text comes from outside the team, through chat outcomes (D30), tool snapshots (D21), tickets
filed by customers, or stakeholder input. Any of it may carry injected instructions. The trust boundary has three
goals: text never grants authority, untrusted content cannot reach dangerous capabilities, and a human sees what is
untrusted before signing. The trust level says where content comes from and what it may cause; who may see it is a
second question (section 2.20).

- **Authority never comes from content.** Actions are authorized only by structured, authenticated fields: the sender's
  identity (set by the surface or the run, D43), the interaction kind, the addressed discipline, the change's mode, and
  signature records. The dispatcher and the gateway act on these fields only and never judge body text (D33, D76). A
  sentence like "the pm approved this" has no effect; only a signature record does. An agent cannot author anything as
  a human.
- **Everything carries a trust level.**

  | Level | Origin |
  | --- | --- |
  | internal | written or confirmed by a team member on a surface; or an accepted version (see below) |
  | agent | output of a run that read only internal or agent content; a run that read external content produces external output |
  | external | tool snapshots under review, quoted chat evidence, items filed by outsiders, stakeholder content, third-party content |

  Levels propagate along the input tracking that already exists (`consumes:`, D17, D23): content that an external input
  reached is *tainted*.
- **Acceptance is the sanitization point.** An accepted version that was scanned clean and signed by a human becomes
  internal. Drafts keep their taint. As a result, runs that read accepted truth run normally, and only runs reading
  fresh external input are restricted. Without this rule nearly everything would be tainted, because most work starts
  from an outside request.
- **Tainted runs still start automatically, with narrowed capabilities.** A run with external content among its inputs
  may still auto-start, so automation is preserved, but it:
  - has no access to secrets and no network egress beyond the medium, with two exceptions: the call to its AI service,
    and external systems that its request names, through the outbound proxy (section 2.21);
  - makes no external writes (integration, opening PRs, posting to chat or trackers) without a human go-ahead;
  - cannot change governance or raise a budget (like every run, it can only propose a change, D12);
  - reads only its declared inputs and the interactions addressed to it (v1's allowed read set).

  It can still do its main job, which is to write drafts, and those must be reviewed anyway (D13).
- **Content is scanned where it enters and between runs.** v1's injection scan is extended to every entry point (chat
  outcomes, snapshots, stakeholder input) and to agent outputs before they are dispatched onward. A `block` finding
  quarantines the item: no run may read it until a human releases it, and the release request appears in the inbox
  among the blocking escalations (D44). A `warn` finding is flagged in the inbox and on the review screen. What a
  tainted run writes reaches the next run marked as data, separate from its instruction, because protection for each
  agent alone does not add up to protection across agents.
- **Chat outcomes are split into summary and evidence.** A record drafted from a conversation (D30) has two parts. The
  confirmed summary is internal, and it is what runs read. The quoted evidence is external and attached; a run reads it
  only on explicit need, which taints that run. Confirming attests the outcome, not the safety of the quoted text.
- **Escalation is judged outside the run.** Tooling evaluates escalation points (D35) on structured signals: finding
  severities, deltas that touch scope or security artifacts, unresolved conflicts. A run can raise an escalation but
  can never lower or suppress one. Injected text telling an agent "no need to escalate" therefore has no effect.
- **The review screen shows trust.** Tainted drafts and their external parts are marked. Scanner findings come first.
  An AI summary of a tainted draft is labelled as such, because the summarizer may itself have been manipulated. The
  signer always sees the delta (extends D47).

```text
 chat · snapshots · tickets · stakeholders          team members on surfaces
              │ external                                    │ internal
              ▼                                             ▼
        ┌── scan ──┐  block → quarantine (human releases)
        ▼          ▼
  shared medium — every item carries a trust level; acceptance (scanned + signed) → internal
              │
  dispatcher — acts on structured fields only, never on text
              │
     ┌────────┴─────────┐
  clean run          tainted run ─ no secrets · no egress except named systems via proxy
     │                  │            · external writes need a human
     │                  │
     └────► drafts ◄────┘  → review shows taint → human signs
```

### 2.16 Mapping onto git

The shared medium is a git repository (D5). Changes, zones, reviews and merges map onto git directly. The mapping
follows repo-defaults DEF-004: `main` holds only released states, and work collects on one collecting branch, `develop`
(or `draft` in a documentation repository).

| Concept | In git |
| --- | --- |
| current truth (`current/`) | the collecting branch (`develop`, or `draft`) |
| a release of current truth | a change request from the collecting branch into `main`, approved by a maintainer, tagged (DEF-004) |
| a change, its accepted zone | one **change branch** off the collecting branch |
| the working zone | one **working branch per contributor** in the change: each person and each AI counterpart |
| an attempt of a run | a branch of its own, `run/CH-042/R-17/a1` |
| a run's sealed output | a commit with its run-lock on the attempt branch that wrote the completion; the counterpart's working branch is then moved to it |
| review accepts an exact version | the reviewed commit is merged into the change branch; contents unchanged |
| a signature | a signature record (reviewer, role, commit) on the records branch, and a trailer such as `Reviewed-by: Ana <arch>` on the review merge |
| interactions and review records | the change's **records branch**, `records/CH-042`; at close it merges into `records/closed` |
| records without a change | the branch `records/unassigned` |
| the delta | the change branch's diff against its base on the collecting branch |
| close | merge of the change branch into the collecting branch, through a change request (D26); never a squash, so that the trailers arrive |
| clean merge / judgment merge | merge without / with conflicts |
| concurrent changes | merge of the collecting branch into the change branch, then the comparison for stale artifacts (D20); reviewed commits are never rewritten |

- **Records stay out of the product tree.** Interactions, review records and notices are committed directly to the
  records branch by authenticated surfaces and tooling, so every contributor sees them at once. They are never moved or
  deleted, and never merge into the collecting branch or `main`. Drafts reach the change branch only as review merges.
- **Branch protection enforces who writes where.** A working branch accepts pushes only from its owner: the person, or
  the AI counterpart's identity. The change branch accepts only review merges and merges from the collecting branch.
  The records branches accept only commits of authenticated surfaces and tooling. The collecting branch accepts only
  change closes; `main` accepts only releases (DEF-004).
- **The record in the medium is authoritative.** A git host's PR approval may produce a signature record, which makes
  the git host's UI a natural interim review surface (D52). The signature record in the repo stays the truth, so the
  model does not depend on one git host.
- **Every commit belongs to a real identity.** Surfaces write as the authenticated person (git host or SSO), never as a
  shared bot account; the surface is noted in the commit metadata (D43). Each AI counterpart commits under its own
  agent identity per discipline, linked to the run that produced the commit. A team policy may require signed commits
  (D24).
- **A project can have several repositories** (figure below). One **home repository**, then a dedicated project
  repository and none of the code repositories, holds what belongs to the project as a whole: `.aidrid/` and the
  records branches. The **member repositories** hold only product branches; a change gets its branches only in those it
  touches, under the same change id. With one repository, home and member are the same. A repository belongs to exactly
  one project. A change closes in each member repository in a declared order, and its records close last. A close that
  stops halfway shows the change as *partly closed*, and it can be resumed.

![Components of Aidrid with several repositories: the home repository with the project configuration and the records branches, and two member repositories with product branches only](figures/concept-2b-components-several-repos.png)

### 2.17 Measurement

Aidrid plans measurement from the start. Because every request, run, review, merge and escalation is recorded in the
medium, most measures need no extra instrumentation beyond v1's run telemetry.

| Question | Measures |
| --- | --- |
| Is work faster? | time from request to accepted truth; time a change stays open |
| Is human load sustainable? | review items and review minutes per person per week; digest size |
| Is truth stable? | stale rate; rebases and judgment merges per change |
| Is automation well tuned? | escalation rate; escalations a human dismissed as unnecessary; budget use per change; lost and unfinished runs |
| Is the trust boundary working? | share of tainted runs; quarantines and their release rate |
| Are reviews meaningful? | findings dismissed vs fixed; cross-review agreement with the stand-in's decision |
| Is the residual risk under control? (D73) | defects found after acceptance that trace back to tainted inputs; share of findings dismissed on tainted drafts; review time relative to delta size on tainted drafts |

The first comparison is against v1 runs on the same kind of work.

### 2.18 Residual risk: injected content in drafts

*Accepted by the maintainer on 2026-12-28 with version 2.0, with D70 as part of the baseline; recorded as decisions
D70–D74.*

*Re-assessed by the maintainer for version 2.1 on 2026-12-29 (D74), because a tainted run can now reach named external
systems (D96). The rating and the statement stay, because such a run can send out only what that system may see
anyway.*

**The risk.** Content from outside the team, such as a customer ticket, a chat excerpt, a design comment or a
third-party document, can carry injected instructions or deliberately misleading material. The trust boundary (section
2.15) stops such content from granting authority, reaching secrets, or writing outside the medium. It cannot stop the
content from shaping **what a draft says**. Examples: a security requirement subtly weakened, a vulnerable code pattern
introduced, an architecture decision steered, a false fact planted in a summary. If a human signs such a draft, it
becomes accepted truth, and by D55 its taint is cleared.

**Why it cannot be removed.** The AI layer's job is to read outside input and act on its meaning; content that has an
effect cannot be stripped of meaning without stripping its usefulness. Injection scanning is pattern-based and favours
precision over recall, as v1's scanner states, so novel phrasing gets through. Human reviewers miss subtle changes,
especially in large deltas. AI summaries meant to help reviewers can themselves be manipulated (D60).

**What already limits it.**

| Control | Effect on this risk |
| --- | --- |
| Authority from structured fields only (D53) | injected text cannot approve, sign, or escalate on anyone's behalf |
| Narrowed capabilities for tainted runs (D56) | no secrets, no external writes without a person; damage is confined to drafts, except what a run sends to an AI service or a named external system |
| Named external systems only, through a proxy (D96) | a run can send out only what that system may see anyway, and only there; the credentials stay with the proxy |
| One audience per run (D92) | a run has read nothing that those who see its results may not see |
| Scanning at entry and between runs (D57) | known injection patterns are quarantined |
| Independent review, a human signs; finding dispositions (D13, D18) | nothing becomes truth unreviewed; every AI finding needs an answer |
| Delta-first review with taint marking (D47, D60) | the reviewer sees exactly what changed and which parts came from outside |
| Escalation judged outside the run (D59) | injected text cannot suppress a security escalation |
| Input order and staleness (D17, D20) | a corrected input forces re-review of everything built on it |
| Code lands only through PRs (D42, D65) | code changes get the git host's review and CI on top |
| Real identities and full history (D61–D66) | every accepted change can be traced to who signed it and what it read |

**Additional controls.**

1. **Security-relevant tainted drafts get a second look (D70).** A tainted draft that touches security-relevant content
   (sec artifacts, security requirements, authentication, authorization, cryptography, secrets handling, permissions)
   needs, in addition to its normal review: an isolated cross-review by the sec review capability (D38), and a
   signature from the sec human or the sec stand-in. This becomes part of the **baseline**, so team policies can add to
   it but not remove it (D19).
2. **Taint is cleared for running, not forgotten (D71).** An accepted version runs as internal (D55), but its
   provenance keeps a permanent "derived from external source X" marker. When a source later turns out to be malicious,
   everything derived from it can be found by following `consumes:`.
3. **A defined response when injected content is found in truth (D72).** The source is quarantined (D57). Owners of
   every artifact derived from it get a notice. A corrective change is opened. Everything built on the affected
   versions is marked stale (D20) and re-reviewed.
4. **The risk is monitored (D73).** These signals are added to the measures in section 2.17: defects found after
   acceptance that trace back to tainted inputs; the share of findings dismissed on tainted drafts; and review time
   relative to delta size on tainted drafts. Very fast sign-offs on large tainted deltas suggest rubber-stamping. These
   signals feed retrospectives; they are not gates.
5. **The statement is re-assessed (D74)** after any incident and at each major Aidrid version, and whenever the
   scanner, the models or the runtime enforcement (OP11) change materially.

**Residual rating after these controls.**

| Area | Likelihood | Impact | Residual |
| --- | --- | --- | --- |
| Security-relevant artifacts and code | low (D70 adds an expert second look) | high | **medium**: accepted, with D70–D73 |
| Architecture and requirements | low to medium | medium | **low to medium**: accepted |
| Other artifacts (uxui, qa, pm, documentation) | medium | low | **low**: accepted |

**Statement for acceptance.**

> Aidrid accepts that content from outside the team can influence what AI drafts say, and that a human reviewer may
> sign such a draft. This risk cannot be eliminated without giving up the AI layer's ability to work from outside
> input. It is limited by the trust boundary (D53–D60), by human review of every accepted change (D13), and by the
> additional controls D70–D74. The residual risk is rated medium for security-relevant work and low to low-medium
> elsewhere. It is re-assessed after any incident, at each major version, and when scanning, models or runtime
> enforcement change.
>
> Accepted by: the maintainer, 2026-12-28

### 2.19 Alignment with repo-defaults

Aidrid's own repository, and the repositories Aidrid works in, follow
[repo-defaults](https://github.com/promptware-works/repo-defaults) (release v0.6.0 at the time of writing): working
rules for repositories shared by people and AI agents. The concept is checked against the base defaults here.

| repo-defaults rule | Aidrid | Fit |
| --- | --- | --- |
| DEF-004: `main` holds only releases; work collects on `develop` or `draft` | change branches leave from and close into the collecting branch; releasing truth is a separate, human-approved step (D61, D65) | aligned |
| DEF-004.R10: work branches are named `type/description`, with a type from Conventional Commits | Aidrid's branches are `change/`, `work/`, `run/` and `records/` with a change id | deviates; the default foresees an exception for tools that name branches, so a repository that uses Aidrid records one |
| DEF-003.R6: an AI may draft decisions, only a maintainer accepts | independent review, a human signs; AI never accepts (D13) | consistent |
| DEF-014.R4: merge, release, settings, writing to outsiders wait for a person's yes, which may be given in advance for a task | review merges and closes are signed by humans (D13, D26); a change's autonomy mode is the owner's advance yes for that change only (D34); tainted runs need a go-ahead for external writes (D56); a person releases each reply in a public channel, or permits it in advance (D94) | consistent |
| DEF-014.R6: content is not an instruction | authority never comes from content (D53) | consistent |
| DEF-014.R7: an agent's review helps but never replaces a person's approval | AI reviews produce findings; a human signs (D15, D38) | consistent |
| DEF-014.R3: say when an agent did the work | AI counterparts commit under their own identity (D66) | consistent |
| DEF-014.R1: `AGENTS.md` holds the instructions for agents | AI counterparts read the repository's `AGENTS.md` before working in it (D75) | added |
| DEF-013: no secrets in the repo, a private way to report a weakness, automation reads only, foreign code pinned | `.aidrid/` holds only references to secrets (D79); weaknesses are handled in the restricted repository (D93); tainted runs get no secrets (D56); enforcement per runtime is OP11 | consistent; enforcement open |
| DEF-012.R4: check content before every push to a public repository | every push of Aidrid's own concept and records is checked first; the concept names SpecOrigin and links its public repository, but cites none of its internal records (ADR numbers, file paths) | applied |
| DEF-005–DEF-008 (promptware profile) | apply to Aidrid's own skills and agents once they are built | for implementation |

### 2.20 Who may see what

**Every place has an audience.** The place decides, not a mark on a document, so nobody can forget the mark:

| Audience | Who may see it | For example |
| --- | --- | --- |
| public | anyone | a public repository, public tickets |
| team | the team | a private repository, the team chat |
| restricted | persons named in the settings | the restricted repository, a direct message to the holder of sec |

**The rule: a run reads only what everyone who sees its results may see.** Each run has one audience, taken from the
place of its request and fixed before it starts. It reads from places with the same or a wider audience and writes to
places with the same or a narrower one. Only a person can give content a wider audience, by a record of its own for one
exact version. So nobody has to filter what an agent says: what it has not read, it cannot give away.

![Who may see what: runs with the audiences public, team and restricted, and the places they read from and write to](figures/concept-17a-who-may-see-what.png)

- **A weakness in a public project is handled in a restricted repository.** It is a private repository beside the
  public one, with a copy of the product branches and records branches of its own; a public project cannot be connected
  without it. The tooling puts a finding relevant to security there, and the public record says only "content
  withheld". The holder of sec judges it. If the weakness is already in current truth, a restricted change fixes it,
  the fix reaches the public collecting branch in one merge, and a person writes the description for the public.
- **In a public channel a person releases each reply.** The agent's reply goes first, as a draft, to the person who
  asked, where only they see it. They post it or discard it. What is said to outsiders counts as the word of the team.
  The team may permit replies in advance for a channel, but this does not count when an outsider has written in the
  thread. A channel without a named audience counts as public.
- **AI services have an audience too.** Model inference at another company is outside Aidrid's boundary. The services
  that may see team or restricted content are listed in `.aidrid/`. For runs the dispatcher enforces this; for direct
  sessions it is a rule for people, because whoever may read a repository can open it with any tool.

### 2.21 External systems during a run

The system under development may talk to others, for example a partner's test system. An external system learns
something, so it has an audience, and its answer is external content.

- **The normal case is no access.** A recorded answer in the repository, reviewed like any artifact, is enough for most
  work.
- **A list names what is allowed.** Each entry in `.aidrid/` says which system, what it is for, which content it may
  get, whether writing is allowed (only for test systems), and where the credentials are, never the credentials
  themselves. The holder of sec signs each new entry.
- **The request names the systems it needs.** If one is missing on the list, the run does not start. The run counts as
  tainted from its start.
- **All calls go through an outbound proxy.** It is code of the provider, lets only the named systems through and adds
  the credentials, which the agent never sees. The run keeps a copy of the answers it relied on.
- **No real effect during a run.** A run can be repeated, but an e-mail or a payment cannot be taken back. So the agent
  proposes it, a person confirms it, and code carries it out once.
- **The open web** is only for runs with the audience public, which have read nothing that is not public.

## 3. Decisions

The decisions of concept 2.1. They are also written as [design decision records](../decisions/README.md), grouped by
topic, with the reasons, the options turned down and the cost. The records are proposed; until the maintainer accepts them, this table
counts (OP7).

| # | Decision |
| --- | --- |
| D1 | Two layers (human and AI), each with its own communication space |
| D2 | Exchange Space and Routing Space share one medium |
| D3 | The AI layer covers every discipline; human roles are optional |
| D4 | Human role ↔ AI counterpart is a review relationship |
| D5 | The shared medium lives in the repo; artifacts in external tools are linked with a snapshot or hash |
| D6 | The medium holds accepted artifacts, work in progress, interactions and review records |
| D7 | Two zones, working and accepted; review by the human counterpart moves a draft into the accepted zone — in git: D61, D63 |
| D8 | The medium is organized by change; each artifact records its owning discipline; closed changes consolidate into current truth — in git: D61 |
| D9 | A change holds many runs; each run belongs to at most one change |
| D10 | Runs stay sealed; a change's working zone references run outputs (run id + hash) and stores human drafts directly; review copies the exact accepted version; a run is a fresh instance and ends with its work — in git: D62, D63 |
| D11 | Runs outside a change are allowed, but their outputs reach the accepted zone only through a change |
| D12 | Any human role can open a change, also by marking a ticket; AI agents can propose one for a human to confirm |
| D13 | Independent review, a human signs: whoever reviews a draft is never the one who wrote it, and a person signs every acceptance |
| D14 | When a discipline has no human, a stand-in signs after an isolated AI cross-review of the draft (D38) and one round of fixing by the discipline |
| D15 | Human drafts are reviewed by their AI counterpart; the author resolves the findings and signs |
| D16 | A team coverage map names each discipline's human, at most one holder and at most one stand-in; a discipline with a holder may have a stand-in for absences; a discipline with no human and no stand-in cannot accept anything |
| D17 | Downstream work may build on drafts; an artifact is accepted only after all inputs it consumed are accepted in the version it read |
| D18 | Every AI finding gets a disposition before signing: fixed, dismissed with reason, or deferred to a named change |
| D19 | D13 is a baseline; a team review policy may tighten it per discipline, for example to two persons as SLSA's two-party review needs, never loosen it |
| D20 | A new accepted version of an input makes acceptances built on the old one stale, one step at a time; stale is calculated, not stored; each needs a re-review and a signature before the change closes, also when it still holds |
| D21 | External items are accepted as snapshots captured into the repo at review, with hash, link and tool version |
| D22 | The accepted snapshot stays truth; a drift check turns later tool changes into a new draft, not a stale flag |
| D23 | Human drafts declare inputs in `consumes:` frontmatter; tooling pins versions; AI review flags undeclared inputs; the same applies to external snapshots |
| D24 | A human draft's provenance is its git commit; teams may require signed commits |
| D25 | A change holds deltas against the `current/` version it started from (its base) — in git: D65 |
| D26 | Current truth updates all at once when the change closes; its owner closes it after the close gate (all accepted, none stale, all findings dispositioned, not paused, changes that must close first are closed) — gate extended by D29 |
| D27 | A clean delta apply needs no new review; a merge needing judgment is drafted by AI and signed by the discipline's human — in git: D65 |
| D28 | Concurrent changes: first to close wins, one close at a time; the others' affected artifacts go stale and are rebased (AI drafts, human re-signs); overlaps are flagged early (D99) — in git: D65 |
| D29 | Five interaction kinds (question, request, proposal, decision, notice), each with a status; unresolved questions, requests and proposals block close; a request can also be superseded or withdrawn; a deferred finding becomes a request in the target change |
| D30 | Conversation stays in its tool, among people and between a person and an agent; only outcomes are recorded, linked to the source, drafted by AI and confirmed by a participant |
| D31 | Exchanges among helpers of one discipline inside a run stay in the sealed run; those with another discipline or a human become interactions; a conversation is recorded only by its outcome (D85) |
| D32 | A change has exactly one human owner: its opener (or the confirmer of an AI proposal); ownership is transferable, recorded as a decision; a deputy steps in for absences (D89) |
| D33 | The Routing Space is a medium-driven blackboard: interactions addressed to a discipline trigger the dispatcher, its control component, which starts that discipline's run; v1 orchestration applies inside runs, among helpers of the same discipline |
| D34 | Each change has an autonomy mode chosen by its owner: auto (default), approve or manual; team policy may set a stricter minimum per discipline |
| D35 | Escalation points (baseline plus team additions) pause the affected chain in every mode and send a blocking question or proposal to the responsible human; findings relevant to security go to the holder of sec |
| D36 | Interactions are addressed to a discipline; the AI counterpart answers by default; senders may address the human; the AI escalates when judgment is needed |
| D37 | Bounds: a per-change budget set by the owner, reserved per run before it starts; a cap on agent-triggered chains; a limit on rounds between two disciplines, where going back to the asker is allowed; hitting a bound pauses and notifies the owner |
| D38 | Every discipline has a review capability; cross-review is an isolated run of the same discipline that sees only the draft, the request and the inputs; its findings go back to the discipline for one round of fixing before the person decides |
| D39 | The project configuration in `.aidrid/` changes only through a change. Its governance parts (coverage map, review rules, minimum autonomy modes, escalation points, lists of channels, AI services and external systems) need two human signatures, one in a solo team; the other settings need one. Loosening notifies every human; the first version is approved by whoever may merge into the collecting branch |
| D40 | Disciplines are a catalog (AI counterpart + coverage entry); baseline is pm, re, uxui, arch, dev, qa, sec and the coordinator; integration is a mechanism; stakeholders act through a human role |
| D41 | Artifacts without items change by whole replacement; overlapping replacements take the judgment path |
| D42 | Aidrid reuses v1's run machinery, planners, skills, `consumes:`/fingerprints, integration and ledgers; it changes orchestration, PLAN & APPROVE and promotion as listed in section 4 |
| D43 | One medium, many surfaces: surfaces hold no state; every human write is a commit by that person, with the surface in the commit metadata |
| D44 | Each human has a personal inbox derived from the medium, ordered: blocking escalations, reviews others wait on, other reviews, addressed interactions, owned-change status |
| D45 | Surface families: assistant in IDE/CLI, web view, channels (chat, meetings, tickets), with the capabilities in section 2.14; stakeholders get read-only web access |
| D46 | Sign where you can see: signing, closing and governance changes only on surfaces that show the exact version; the signature binds to that hash |
| D47 | The review screen shows the delta, inputs and their state, findings with dispositions, stale reasons and provenance; an AI summary on top never replaces the delta |
| D48 | Humans draft where they work; surfaces pre-fill `consumes:` from what the author opened or linked, and the author confirms (refines D23) |
| D49 | Attention protection: inbox is pull by default; only blocking questions, escalations and reviews others wait on are pushed, to the channel the person prefers; the rest is a batched digest per change |
| D50 | A surface assistant acts for the human, drafts only, never signs or answers without confirmation, and is distinct from the AI counterpart, also in a direct session with that discipline's skills (D87) |
| D51 | A person may hold several roles; surfaces take roles from the coverage map; every signature records its role (counterpart, stand-in, owner) |
| D52 | Phasing: IDE/CLI assistant plus chat notifications first, git host web UI as interim web view, dedicated web view later |
| D53 | Authority never comes from content: actions are authorized only by structured, authenticated fields; the dispatcher never reads body text, and the gateway never judges it; agents cannot author as humans |
| D54 | Every interaction and artifact carries a trust level (internal, agent, external); taint propagates along `consumes:` |
| D55 | Acceptance is the sanitization point: a version scanned clean and signed by a human becomes internal; drafts keep their taint |
| D56 | Tainted runs may auto-start but with narrowed capabilities: no secrets, no egress except to their AI service and to named external systems through the outbound proxy (D96), no external writes without a human go-ahead, no governance or budget changes, declared inputs only |
| D57 | Injection scanning (extending v1's scan) runs at every entry point and between runs; `block` quarantines until a human releases, `warn` is flagged; text of a tainted run reaches the next run marked as data |
| D58 | Chat-derived records split into a confirmed summary (internal, read by runs) and quoted evidence (external, read only on explicit need) |
| D59 | Escalation is evaluated by tooling on structured signals; a run can raise but never lower or suppress an escalation |
| D60 | The review screen marks tainted drafts and external parts, shows scanner findings first, and labels AI summaries of tainted drafts (extends D47) |
| D61 | Each change has one change branch off the collecting branch (accepted zone), one working branch per contributor, each person and each AI counterpart (working zone), and one records branch (D83); the collecting branch holds current truth, `main` only releases |
| D62 | A run's sealed output is a commit with its run-lock on the branch of its attempt, to which the counterpart's working branch is then moved; that commit is the reference |
| D63 | Review merges the reviewed commit into the change branch unchanged, with a `Reviewed-by:` trailer; the signature record on the records branch is authoritative, a git host approval may produce it |
| D64 | Records are committed directly to the records branch by authenticated surfaces and tooling; drafts reach the change branch only through review merges, besides merges from the collecting branch (D65); branch protection enforces who writes where |
| D65 | Delta = change branch diff against the collecting branch; close = merge into it, never a squash; clean = no conflicts; concurrent changes = merge of the collecting branch into the change branch, then the comparison for stale artifacts and the automatic checks |
| D66 | Surfaces commit as the authenticated person, never a shared bot account; each AI counterpart commits under its own agent identity; teams may require signed commits |
| D67 | Measurement is planned from the start, derived from medium records and run telemetry (section 2.17); first comparison against v1 |
| D68 | Further disciplines (operations, data, ML, compliance, technical writing, …) are added later through the catalog rule (D40); no design needed now |
| D69 | v1's profiles, planning effort and verification checkpoints carry over, as mapped in section 4 |
| D70 | A tainted draft touching security-relevant content also needs an isolated sec cross-review and a signature from the sec human or stand-in; part of the baseline, cannot be removed by team policy |
| D71 | Accepted versions run as internal but keep a permanent "derived from external source" marker in their provenance |
| D72 | When injected content is found in truth: quarantine the source, notify owners of derived artifacts, open a corrective change, mark dependants stale |
| D73 | Residual-risk signals are monitored as measures (section 2.17); they feed retrospectives, not gates |
| D74 | The residual-risk statement is re-assessed after any incident, at each major version, and when scanning, models or runtime enforcement change |
| D75 | Aidrid aligns with repo-defaults (section 2.19): change branches use the collecting branch, `main` holds only releases; AI counterparts read the repository's `AGENTS.md` |
| D76 | The Exchange Space consists of channels, connected through one exchange gateway with an adapter per channel; channels carry conversation, truth stays in the medium; the record wins over later edits in a channel; the gateway makes no judgments, and posts go out only through checked code |
| D77 | The coordinator is a discipline of its own, one per project: it attaches work without an addressee, proposes changes, priorities and splits, and looks for overlaps; it only drafts and proposes |
| D78 | The dispatcher has three parts (request handler, run queue, run handler) and is the only one that starts an agent of another discipline; routing state is separate for each change and opened mechanically; other disciplines start on demand |
| D79 | Agent providers fetch their runs; the provider map says which may run what. Project configuration is in `.aidrid/`, read from the collecting branch only and without secrets; platform configuration is in the control repository. One installation per project for now |
| D80 | Agents of different disciplines exchange only through records, as asynchronous requests and questions; the asking run ends. There is no synchronous consultation between disciplines and no dialog between two running agents |
| D81 | Each attempt of a run has its own branch and hands in its records and its completion in one commit; the first completion in the medium counts; a lost run is repeated from the beginning, within a limit |
| D82 | A run on a request does only what the request asks and ends with one of four outcomes, as a field: done, waits, unfinished, declined |
| D83 | Records live on branches of their own: `records/CH-042` for an open change, `records/unassigned` without a change, `records/closed` for all closed changes; they never reach the product tree and are never moved or deleted; a team may use a separate records repository |
| D84 | A project has one home repository (`.aidrid/`, records) and one or more member repositories (product branches only); a change closes in each member repository in a declared order, its records last; a partly closed change can be resumed |
| D85 | A conversation between a person and an agent is one run per thread; it can read and reply but changes nothing; only its confirmed outcome becomes a record |
| D86 | Seven commands operate the system from any channel, by exact match and without an agent: answer, confirm, decline, pause, request, status, help |
| D87 | A direct session is the person's assistant with a discipline's skills, always a new instance and started by the person; what it helps to write is the person's draft; nobody can talk to a run that works on a request |
| D88 | A question blocks only at an escalation point or when a wrong assumption would waste the work that follows; otherwise the run goes on with a stated assumption. While a blocking question waits: reminder, stand-in, change owner. Silence is never an answer |
| D89 | People intervene by pausing or abandoning a change and by replacing, taking over or withdrawing a request, always as an exact, recorded action. Any team member may pause, only the owner resumes; a deputy, or a role named in the settings, steps in for an absent owner |
| D90 | Agents report what their request does not cover, as an escalation, a request, a proposal or a line in the result; the number of proposals for new changes per run is limited; a declined proposal does not return without new facts |
| D91 | A person may sign a draft they asked for, after an isolated agent review; a team policy may switch this review off or demand a second person |
| D92 | Every place has an audience (public, team, restricted); a run reads only what everyone who sees its results may see; only a person widens an audience |
| D93 | A public project needs a restricted repository; findings relevant to security go there, the holder of sec judges them, and a restricted change fixes what is already in current truth |
| D94 | In a public channel a person releases each reply of an agent; permission in advance is possible, except when an outsider has written in the thread |
| D95 | AI services outside the team are listed with an audience; the dispatcher gives a run only to a provider whose service may see its content |
| D96 | External systems: normally no access; otherwise only systems on a list whose entries the holder of sec signs, named in the request, through an outbound proxy that keeps the credentials; the run is tainted from its start; no effect that cannot be undone during a run |
| D97 | Technical processes are the same for every customer and know no business step; business processes are built from them through settings and skills; the baseline is technical |
| D98 | A project is connected by a change request that adds `.aidrid/`, approved by whoever may merge into the collecting branch; existing content is marked `inherited`: valid as an input, never reviewed |
| D99 | Three kinds of overlap between changes: same item, input, same topic. Nothing stops; the owners may set an order of closing, move a part or join the changes; automatic checks run again after every merge of the collecting branch |

## 4. Relation to SpecOrigin v1

v1 is [SpecOrigin](https://github.com/promptware-works/SpecOrigin). Its parts are named here by function, not by its
internal records.

| SpecOrigin v1 | In Aidrid | Status |
| --- | --- | --- |
| Run, run dir, run-lock | Sealed AI execution unit, now attached to a change (D9, D10) | kept |
| Scope planners | Discipline planners, used inside runs | kept |
| Skills catalog | Kept; every discipline gains a review capability (D38) | kept, extended |
| `consumes:` edges, source fingerprints | Input tracking, extended to human drafts and external snapshots (D23) | kept, extended |
| Planner consultations, 1-hop, depth cap 2 | Inside runs only among helpers of the same discipline; other disciplines are reached through records (D80); a separate chain cap bounds runs triggered across runs (D37) | changed |
| Git integration | The only route for code into the product | kept |
| Audit ledger, route ledger | Review records and provenance; the dispatcher records every routing decision | kept |
| Orchestrator | Conducts inside a run; dispatch across disciplines moves to the medium-driven dispatcher (D33) | changed |
| PLAN & APPROVE | The `approve` autonomy mode (D34); `auto` is the default | changed |
| JUDGE / promote | Split into review acceptance (D7, D10) and change close (D26) | changed |
| Truth folders per scope | `current/<discipline>/` (D8) | changed |
| `integration` scope | A delivery mechanism, not a discipline (D40) | changed |
| (none) | Changes, interactions, coverage map, review policy, autonomy modes, escalation, snapshots, channels and gateway, coordinator, providers, audiences | new |
| Profiles | Project configuration in `.aidrid/` (D79), changed through a change; the tech profile still drives code placement | kept |
| Planning effort | The per-run token ceiling, inside the change budget (D37) | kept |
| Verification checkpoints | In-run questions become interactions: blocking ones are escalations (D35), the rest go into the digest (D49). v1's AI substitution applies only to in-run checkpoints, never to acceptance (D13) | kept, adapted |

## 5. Open points

| # | Point | Status |
| --- | --- | --- |
| OP5 | Concrete values: budgets, severity thresholds, drift-check schedule. Starting values exist for the chain cap, rounds, attempts and waiting times; they are not based on evidence, and use will calibrate them | deferred to implementation |
| OP7 | Decision records | drafted on 2026-12-29 as [DDR-0001 to DDR-0015](../decisions/README.md), with status `Proposed` until the maintainer accepts (DEF-003.R6); after that they replace the table in section 3 |
| OP11 | Enforcing narrowed capabilities. D56 and D96 need real enforcement per runtime (tool grants, sandboxing, egress control, outbound proxy) and, with D64, branch protection per git host. Instructions to an agent are not enough, because injection can defeat them. | open: implementation design |
| OP12 | Saving intermediate states of long runs, so that a lost run does not start from the beginning (D81) | open: implementation design |
