# Aidrid — concept 2.1

**Aidrid** (AI-Driven Development) is a concept for AI-supported software development across the whole SDLC. It builds
on [SpecOrigin](https://github.com/promptware-works/SpecOrigin), an earlier framework by the same maintainer (called v1
here), but it is a new concept, not a rename: it uses what we have learned since about how AI and people actually work
together on software.

- Status: version 2.1, accepted by the maintainer on 2026-12-29 and amended the same day, when its decisions were
  accepted as [design decision records](../decisions/README.md) (DDR; what changed is in section 3). It replaces
  version 2.0 of 2026-12-28. If this text and a record differ, the record wins. Later amendments are dated.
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

**Business processes and technical processes.** Business processes are what people do and how they do it, such as
opening a change, reviewing and signing. Aidrid brings a default for each value and rule, and the customer may change
it through the settings in `.aidrid/` and the skills of the disciplines. Fixed are only the limits of these settings
and the **baseline**, which can be tightened, never loosened (D97, D100). Technical processes are what agents and the
system do; they are the same for every customer, except for the values that the customer sets (D97). A customer's own
processes, for example an intake or a security approval, are built from both and add no mechanism. What a customer may
set, with defaults and limits, is in [DDR-016](../decisions/DDR-016-what-the-customer-decides.md).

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
  change's accepted zone. This keeps v1's rule that accepted bytes equal attested bytes. In git, the reviewed commit
  is merged into the change branch with its contents unchanged. Reviewing "the latest draft" is not possible; a review
  always names the version it saw. The merge may bring in nothing that the signature does not name; otherwise it is
  refused.
- **Loose runs are allowed but cannot be accepted directly.** The AI layer may run outside any change, for exploration
  or a standalone skill. Its outputs reach the accepted zone only after the run is attached to a change and reviewed
  there.
- **Humans open changes; AI can propose them.** By default any human role can open a change, also by marking a ticket
  for Aidrid; the customer may restrict who (D12). An AI agent can propose one, for example when the sec agent finds a
  vulnerability, and a human confirms it. A proposal is an interaction record.
- **A run on a request does only what the request asks.** What it notices beside it, it reports as an escalation, a
  request, a proposal or a line in its result. It may propose only a few new changes (default three, D103). It writes
  on the branch of its attempt and its records, and nothing else.
- **Every run on a request ends with one of four outcomes:** *done*, *waits* (for a person, a discipline or an external
  system), *unfinished* (its own budget is used up) or *declined*. The outcome is a field, because the dispatcher reads
  no text.
- **A lost run is repeated safely.** Each attempt has a branch of its own and hands in all its records with its
  completion in one commit, so it has done either everything or nothing. The completion that is first in the medium
  counts. After a limit on attempts (starting value three) the change owner gets a notice.
- **An existing code base starts as `inherited`.** What is on `develop` when the project is connected is scanned, is
  valid as an input and counts as internal, but is marked as never reviewed. What the scan blocks is quarantined. The
  mark goes away piece by piece, as changes touch and review it.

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
| Human, who holds the discipline or stands in for it | (the author) | AI counterpart reviews | the human author |
| Human, anyone else | present or absent | AI counterpart reviews, then the holder or stand-in | the holder or stand-in |

- **Review runs both ways.** Humans review their AI counterpart's drafts, and AI counterparts review human drafts.
  With a human author, the AI review produces findings; the author addresses them and then signs, if they hold the
  discipline or stand in for it. Otherwise its holder or stand-in also reviews the draft, and signs. The review record
  shows each finding and how it was resolved.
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
  the change shows as partly closed (section 2.16). By default the change's owner (D32) closes it; the customer may
  name another role, but it is always a person (D26). Closing is consent-gated, like v1's promote. If the owner is
  absent, a deputy named at the opening steps in, or a role named in the settings takes over (D89). If a role that the
  customer named to close is absent, its stand-in closes, not the owner.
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
| question | asks for information | any role, either layer | answered or withdrawn |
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
  | pause a change | no new runs on requests; running ones finish; people and conversations go on | any team member by default, the owner always; only the owner resumes |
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
  request and everything that comes from it, and a blocking question or proposal goes to a person. The chain resumes
  by itself when it is answered. Baseline escalation points: a high-severity finding and an answer that needs human
  judgment (to the discipline's human or stand-in), a security-relevant finding (to the holder of sec, or its stand-in
  where there is no holder), a scope change and a conflict between disciplines (to the change owner). A team policy
  may add more. Escalation is an early warning, not a gate: if an AI misjudges severity, review (D13, D18) still
  catches it before anything becomes truth.
- **Bounds stop runaway chains.** Each change has a budget that the owner sets and can raise. The dispatcher sets the
  budget of a run aside before the run starts, so the change cannot be overspent. A chain of agent-triggered runs is
  capped in length, and the rounds between two disciplines are limited (defaults ten and three, D102). Going back from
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
- **Governance artifacts are changed only through a change.** The coverage map, the review policy, the minimum
  autonomy modes, the escalation points, the lists of channels, AI services and external systems, and the list of
  security-relevant content (D70) live in `.aidrid/`. They change like any other truth, through a change, but need two
  human signatures: one from a person who may merge into the collecting branch, the other from any other person in the
  coverage map. A team with only one human signs alone. The other settings in `.aidrid/`, such as budgets and waiting
  times, need one signature, from a person who may merge into the collecting branch, because they change often and do
  not decide who signs. Settings that say who may open, close or pause a change, who steps in for an owner or across
  changes, who belongs to *restricted*, and which channel identity belongs to which team member need two as well
  (D107). A change that loosens a policy (while staying above the baseline) also sends a notice to every human in
  the team. The first version is an exception, because no coverage map exists yet: whoever may merge into the
  collecting branch on the git host approves it.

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
  *them*, across all changes. It is computed, never stored. By default it lists, in this order (the customer may change
  the order, but nothing that waits for the person is hidden):
  1. blocking escalations (D35);
  2. reviews to sign that other work is waiting on (input order, D17);
  3. other reviews to sign, as holder or stand-in (D4, D14);
  4. questions and requests addressed to them, proposals to confirm (D29, D36);
  5. for changes they own: the close-gate status and notices (D26, D29).
- **Surface families, chosen by how people work:**

  | Action | Assistant in IDE/CLI | Web view | Chat and meetings |
  | --- | --- | --- | --- |
  | Inbox, changes, artifacts | full | full | summaries with links |
  | Write a draft | yes (files in the repo) | yes (prose; external tools via snapshot, D21) | no |
  | Answer a question, handle a request | yes | yes | yes, recorded after confirmation (D30) |
  | Confirm a proposal or decision, acknowledge a notice, approve a run plan | yes | yes | yes, when the full content fits in the message; otherwise a link |
  | Sign a review | yes, with a confirmation outside the session (D108) | yes | no, a link |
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
  change or stand-alone, and always gets a new instance. It has the rights of the person and is not the AI
  counterpart, so what it helps to write is the person's draft, which the counterpart reviews. The session records the
  external content that it opens, and the draft is then tainted (section 2.15). Nobody can talk to a run that is
  working on a request.
- **An agent never starts by talking.** It starts with a record: a question, a proposal or a draft. The gateway
  delivers it to the channel that the person prefers, in one thread per discipline and change, under the discipline's
  agent identity.
- **Sign where you can see.** Signing a review, closing a change and changing governance are allowed only on a surface
  that shows the exact version being signed. Chat can link to that view but cannot sign. A signature is bound to the
  version hash on screen (D10). It counts only with a confirmation by the person that no agent can give, not even in a
  direct session (D108).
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
  are pushed, through chat. Everything else arrives as a batched digest, grouped by change. The customer may change what
  is pushed, but blocking escalations always are (D49).
- **The surface assistant drafts; the human commits.** Each surface may have an assistant that explains, summarizes and
  drafts answers. It acts *for the human*, in the human layer, and is not the discipline's AI counterpart, also when it
  uses that discipline's skills in a direct session. It never signs and never answers on a person's behalf without
  their confirmation.
- **One person, several roles.** A person may hold several roles, and in a solo team holds all of them. Surfaces know
  a person's roles from the coverage map (D16). Every signature records the role it was given in: holder, stand-in,
  owner, deputy, closer or settings approver (D51).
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
  | internal | written or confirmed by a team member on a surface, unless it is tainted; an accepted version (see below); or `inherited` content that passed the scan (section 2.5) |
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
  - has no access to secrets and no network egress beyond the medium, except the call to its AI service, the external
    systems that its request names, through the outbound proxy, and the two cases without a list in section 2.21;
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
  records branch by authenticated surfaces and tooling, so every contributor sees them at once. They are never moved
  or deleted, with one exception: a person may remove content that must not be kept, such as a password or personal
  data. The record itself stays, with its id and a note of who removed what kind of content and why. Records never
  merge into the collecting branch or `main`. Drafts reach the change branch only as review merges.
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

The first comparisons are against v1 runs, and against one coding agent with a pull request, on the same kind of work.
The second one shows whether an agent for each discipline is worth its price, and it does not need the whole platform.

### 2.18 Residual risk: injected content in drafts

*Accepted by the maintainer on 2026-12-28 with version 2.0, with D70 as part of the baseline; recorded as decisions
D70–D74.*

*Re-assessed by the maintainer for version 2.1 on 2026-12-29 (D74), because a tainted run can now reach named external
systems (D96). The rating and the statement stay, because such a run can send out only what that system may see
anyway.*

*Re-assessed by the maintainer on 2026-12-30 for two parts that were named the day before: existing content (D98) and
direct sessions (D87). The rating of drafts stays. A row for actions, a control (D108) and a sentence in the statement
are new.*

**The risk.** Content from outside the team, such as a customer ticket, a chat excerpt, a design comment or a
third-party document, can carry injected instructions or deliberately misleading material. The trust boundary (section
2.15) stops such content from granting authority, reaching secrets, or writing outside the medium. It cannot stop the
content from shaping **what a draft says**. Examples: a security requirement subtly weakened, a vulnerable code pattern
introduced, an architecture decision steered, a false fact planted in a summary. If a human signs such a draft, it
becomes accepted truth, and by D55 its taint is cleared.

**A second kind of harm: injected text can act, not only persuade.** Two cases are outside the narrowed capabilities:

- **A direct session** keeps the rights of the person, with their secrets and network access, also after it has opened
  external content (D87). Its draft is tainted, but the session itself is not narrowed.
- **Existing content** is only scanned when a project is connected, and then counts as internal (D98). A scan can miss
  injected text in new wording. Runs that read it keep their capabilities, and D70 does not apply to it.

**Why it cannot be removed.** The AI layer's job is to read outside input and act on its meaning; content that has an
effect cannot be stripped of meaning without stripping its usefulness. Injection scanning is pattern-based and favours
precision over recall, as v1's scanner states, so novel phrasing gets through. Human reviewers miss subtle changes,
especially in large deltas. AI summaries meant to help reviewers can themselves be manipulated (D60).

**What already limits it.**

| Control | Effect on this risk |
| --- | --- |
| Authority from structured fields only (D53) | injected text cannot approve, sign, or escalate on anyone's behalf |
| Narrowed capabilities for tainted runs (D56) | no secrets, no external writes without a person; damage is confined to drafts, except what a run sends to an AI service, a named external system or, if it has read only public content, the open web |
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

1. **Security-relevant tainted drafts get a second look (D70).** A tainted draft that touches security-relevant
   content (sec artifacts, security requirements, authentication, authorization, cryptography, secrets handling,
   permissions) needs, in addition to its normal review: an isolated cross-review by the sec review capability (D38),
   and a signature from the sec human or the sec stand-in. This becomes part of the **baseline**, so team policies can
   add to it but not remove it (D19). Tooling recognizes such content by a list of paths and kinds of content in
   `.aidrid/`. An agent or a person can also mark a draft, but nobody can remove a mark that the list set.
2. **Taint is cleared for running, not forgotten (D71).** An accepted version runs as internal (D55), but its
   provenance keeps a permanent "derived from external source X" marker. When a source later turns out to be malicious,
   everything derived from it can be found by following `consumes:`.
3. **A defined response when injected content is found in truth (D72).** The source is quarantined (D57). Owners of
   every artifact derived from it get a notice. A corrective change is opened. Everything built on the affected
   versions becomes stale (D20) and is re-reviewed.
4. **The risk is monitored (D73).** These signals are added to the measures in section 2.17: defects found after
   acceptance that trace back to tainted inputs; the share of findings dismissed on tainted drafts; and review time
   relative to delta size on tainted drafts. Very fast sign-offs on large tainted deltas suggest rubber-stamping. These
   signals feed retrospectives; they are not gates.
5. **The statement is re-assessed (D74)** after any incident and at each major Aidrid version, and whenever the
   scanner, the models or the runtime enforcement (OP11) change materially.
6. **No agent can give a signature (D108).** A signature, also one that closes a change or approves settings, needs a
   confirmation by the person that a direct session cannot give, for example with a hardware key or a separate sign-in
   in the web view. This is part of the **baseline**. It protects the signature, not secrets or other rights.

**Residual rating after these controls.** These are judgments, not measurements. They assume that the controls are
enforced, which is still open (OP11).

| Area | Likelihood | Impact | Residual |
| --- | --- | --- | --- |
| Security-relevant artifacts and code | low (D70 adds an expert second look); low to medium for existing content, where D70 does not apply | high | **medium**: accepted, with D70–D73 |
| Architecture and requirements | low to medium | medium | **low to medium**: accepted |
| Other artifacts (uxui, qa, pm, documentation) | medium | low | **low**: accepted |
| Actions of a direct session, or of a run that reads existing content | medium for a session, low for a run | high | **medium to high**: accepted, with D108 |

**Statement for acceptance.**

> Aidrid accepts that content from outside the team can influence what AI drafts say, and that a human reviewer may
> sign such a draft. It also accepts that injected text can misuse the rights of a direct session, or of a run that reads
> existing content. These risks cannot be eliminated without giving up the AI layer's ability to work from outside
> input. They are limited by the trust boundary (D53–D60), by human review of every accepted change (D13), and by the
> additional controls D70–D74 and D108. For drafts, the residual risk is rated medium for security-relevant work and low
> to low-medium elsewhere. For the actions of a direct session, or of a run that reads existing content, it is rated
> medium to high. The statement is re-assessed after any incident, at each major version, and when scanning, models or runtime
> enforcement change.
>
> Accepted by: the maintainer, 2026-12-28; in this version 2026-12-30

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
  public one, with a copy of the product branches and records branches of its own; a public project cannot be
  connected without it. The tooling puts a finding relevant to security there, and the public record says only
  "content withheld". The holder of sec, or its stand-in where there is no holder, judges it, and the answer is the
  disposition of the finding. Whoever signs in a restricted change must be among the persons who may see the
  restricted repository. If the weakness is already in current truth, a restricted change fixes it, the fix reaches
  the public collecting branch in one merge, and a person writes the description for the public.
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
  themselves. The holder of sec, or its stand-in where there is no holder, signs each new entry. The signatures are
  also the go-ahead that D56 asks for when a run writes to a test system.
- **The request names the systems it needs.** If one is missing on the list, the run does not start. The run counts as
  tainted from its start.
- **All calls go through an outbound proxy.** It is code of the provider, lets only the named systems through and adds
  the credentials, which the agent never sees. The run keeps a copy of the answers it relied on.
- **No real effect during a run.** A run can be repeated, but an e-mail or a payment cannot be taken back. So the agent
  proposes it, a person confirms it, and code carries it out once.
- **Two cases need no list.** Runs with the audience public, which have read nothing that is not public, may search
  the open web. And a run may fetch exactly the library file whose version and checksum are fixed in an accepted file.

## 3. Decisions

The decisions of concept 2.1 are in the [design decision records](../decisions/README.md), grouped by topic, with the
reasons, the options turned down and the cost. The numbers D1 to D99 stay, because all documents refer to them; D100 to
D108 are new. The records form three clusters:

| Cluster | Record | Decisions |
| --- | --- | --- |
| Business processes | [DDR-003: Independent review, a human signs](../decisions/DDR-003-independent-review-a-human-signs.md) | D4, D7, D13, D14, D15, D16, D18, D19, D38, D46, D51, D91, D108 |
| Business processes | [DDR-008: Owning and steering a change](../decisions/DDR-008-owning-and-steering-a-change.md) | D12, D26, D32, D34, D35, D37, D59, D88, D89 |
| Business processes | [DDR-009: Disciplines, coordinator and business processes](../decisions/DDR-009-disciplines-coordinator-and-business-processes.md) | D40, D68, D77, D97 |
| Business processes | [DDR-016: What the customer decides](../decisions/DDR-016-what-the-customer-decides.md) | D39, D98, D100, D101, D102, D103, D104, D105, D106, D107 |
| Business processes | [DDR-017: How people work with Aidrid](../decisions/DDR-017-how-people-work-with-aidrid.md) | D23, D30, D44, D48, D49, D86, D87 |
| Technical processes | [DDR-001: Two layers on one shared medium](../decisions/DDR-001-two-layers-on-one-shared-medium.md) | D1, D2, D3, D5, D6, D8 |
| Technical processes | [DDR-002: Changes, runs and attempts](../decisions/DDR-002-changes-runs-and-attempts.md) | D9, D10, D11, D62, D81, D82, D90 |
| Technical processes | [DDR-004: Versions, inputs and stale](../decisions/DDR-004-versions-inputs-and-stale.md) | D17, D20, D21, D22, D24 |
| Technical processes | [DDR-005: Closing and concurrent changes](../decisions/DDR-005-closing-and-concurrent-changes.md) | D25, D27, D28, D41, D65, D99 |
| Technical processes | [DDR-006: Interactions and exchange between disciplines](../decisions/DDR-006-interactions-and-exchange-between-disciplines.md) | D29, D31, D36, D80 |
| Technical processes | [DDR-007: Dispatcher, providers and configuration](../decisions/DDR-007-dispatcher-providers-and-configuration.md) | D33, D78, D79 |
| Technical processes | [DDR-010: Channels, surfaces and conversations](../decisions/DDR-010-channels-surfaces-and-conversations.md) | D43, D45, D47, D50, D52, D76, D85 |
| Technical processes | [DDR-011: Trust boundary and residual risk](../decisions/DDR-011-trust-boundary-and-residual-risk.md) | D53, D54, D55, D56, D57, D58, D60, D70, D71, D72, D73, D74 |
| Technical processes | [DDR-012: Branches, records and repositories in git](../decisions/DDR-012-branches-records-and-repositories-in-git.md) | D61, D63, D64, D66, D83, D84 |
| Technical processes | [DDR-013: Audiences: who may see what](../decisions/DDR-013-audiences-who-may-see-what.md) | D92, D93, D94, D95 |
| Technical processes | [DDR-014: External systems during a run](../decisions/DDR-014-external-systems-during-a-run.md) | D96 |
| The Aidrid project itself | [DDR-015: Reuse, measurement and repo-defaults](../decisions/DDR-015-reuse-measurement-and-repo-defaults.md) | D42, D67, D69, D75 |

**Regrouped on 2026-12-29.** The records mixed what people do with what the system does. Decisions on business processes
now stand together, and DDR-016 lists everything that a customer may set. These decisions have a new text or are
new; the maintainer accepted the records that hold them, DDR-008, DDR-009, DDR-016 and DDR-017, the same day:

- **D97:** business processes are what people do and what a customer may set; before, everything that is the same for
  every customer was technical.
- **D12, D26, D44, D49, D89:** who opens, closes and pauses a change, the order of the inbox and what is pushed are
  defaults that a customer may change within a limit; before, they were fixed.
- **D100 to D107** are new: the baseline in one place, the starting values as defaults, and which further settings need
  two signatures.

**Amended on 2026-12-30.** The records hold the dated amendments.

- **D51:** a signature can also record the roles *deputy*, *closer* and *settings approver*.
- **D26:** if the settings name a role to close and it is absent, its stand-in closes.
- **D39:** the single signature for the other settings comes from a person who may merge into the collecting branch.
- **D97:** the limits in DDR-016 are fixed too, not only the baseline.
- **D107:** the link between a channel identity and a team member needs two signatures.
- **DDR-016, table:** sec and the coordinator always stay in use; the team budget is added; the order of closing is
  removed, because each change declares its own.
- **D108** is new, and D100 names it: a signature needs a confirmation that no agent can give.
- **Section 2.18:** the residual risk was assessed again, with a new row for actions.

**Changed with the acceptance on 2026-12-29.** These decisions are not the same as in the version of 2.1 that was
accepted earlier that day. The [review of the records](../decisions/reviews/2026-12-29-ddr-001-to-015.md) says why.

- **D15:** the author signs only for a discipline that they hold or stand in for; otherwise the holder or stand-in
  reviews and signs.
- **D35, D93, D96:** where sec has no holder, its stand-in decides.
- **D39:** says whose two signatures are needed; the list of security-relevant content is a governance part.
- **D51:** the role in a signature is called *holder*, not *counterpart*.
- **D56, D96:** name two cases without a list: the open web and a known library.
- **D63:** a merge may bring in nothing that the signature does not name.
- **D67:** a second comparison, with one coding agent.
- **D70:** says who recognizes security-relevant content.
- **D72:** dependants *become* stale; nothing is marked.
- **D83:** content that must not be kept may be removed from a record.
- **D85:** one thread for each discipline in a change; an agent starts contact only with a record.
- **D87:** external content that a direct session opens taints its draft.
- **D93:** the answer about a weakness is the disposition of the finding.
- **D98:** existing content is scanned and counts as internal.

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
| OP5 | Concrete values: budgets of a change and of the team, severity thresholds, drift-check schedule, starting list of security-relevant content (D70). Defaults exist for the chain cap, rounds and waiting times (D101 to D106) and a starting value for attempts; they are not based on evidence, and use will calibrate them | deferred to implementation |
| OP7 | Decision records | closed on 2026-12-29: the maintainer accepted [DDR-001 to DDR-015](../decisions/README.md); they replace the table in section 3. Regrouped the same day, with DDR-016 and DDR-017 as new records, accepted too |
| OP11 | Enforcing narrowed capabilities. D56 and D96 need real enforcement per runtime (tool grants, sandboxing, egress control, outbound proxy) and, with D64, branch protection per git host. D108 needs a confirmation that a direct session cannot give. Instructions to an agent are not enough, because injection can defeat them. | open: implementation design |
| OP12 | Saving intermediate states of long runs, so that a lost run does not start from the beginning (D81) | open: implementation design |
| OP15 | How the restricted repository of a public project (D93) goes together with several member repositories (D84) | open |
| OP16 | Two questions in git: how a review merge brings in only what was signed, although a working branch can hold several drafts (D61, D63), and how content is removed from a record, although git keeps old versions (D83) | open: later architecture decisions |
