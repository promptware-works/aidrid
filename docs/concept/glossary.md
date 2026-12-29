# Aidrid — glossary

- Status: accepted together with [concept 2.1](vision.md), 2026-12-29, and amended the same day with the [decision
  records](../decisions/README.md). In parentheses: the decisions that a term comes from.
- Rule: one term, one meaning. A document that needs a different meaning uses a different word. New terms are added
  here first.
- Runtime terms such as *principal*, *trust domain* and *harness* are defined in the [promptarch
  glossary](https://github.com/promptware-works/promptarch/blob/main/GLOSSARY.md) and are used here in that sense.

![Figure 16: the terms and how they belong together](figures/concept-16-terms.png)

Figure 16: the terms and how they belong together. It is not a data model. Signatures and findings are written as
records too; they have their own boxes because they relate to one version.

- A discipline has at most one holder and at most one stand-in, so it is always clear who signs.
- A repository belongs to exactly one project, for now, because each project has its own installation.
- A change has exactly one owner. The deputy only steps in.

**Accepted zone.** The part of a change that holds reviewed and signed versions. In git: the change branch. Contrast
with *working zone*. (D7, D61)

**Agent provider.** One of Aidrid's own runtimes. It claims runs from the dispatcher, within what the provider map
allows it, and starts a fresh discipline-agent instance for each. (D79)

**AI layer.** The agents, skills, plugins and clusters of all disciplines, and the Routing Space they work through. It
covers every discipline. (D1, D3)

**Architecture decision record (ADR).** A record of a lasting choice about how Aidrid is built: technology, components,
formats, protocols. It follows the *design decision records*. Not the same as the architecture decisions that the
discipline arch writes in a project that uses Aidrid.

**Attempt.** One try at a run, by one provider under one lease. Each attempt writes its own branch,
`run/CH-042/R-17/a2`; only the attempt that writes the completion record counts, and its branch is then promoted to the
counterpart's working branch. (D81)

**Audience.** Who may see a place and what is in it: *public*, *team* or *restricted*. The place decides, not a mark on
a document. A run reads only what everyone who sees its results may see. Contrast with *trust level*. (D92)

**Autonomy mode.** How far the runs of a change start on their own: `auto` (default), `approve` (a person approves each
run's plan) or `manual`. Set by the change owner; a team policy may set a stricter minimum per discipline. (D34)

**Baseline.** The minimum rules that protect acceptance and security. Team policies may add to it, never go below it.
Contrast with *default*. (D19, D70, D100)

**Business process.** What people do and how they do it, such as opening a change or reviewing and signing. Aidrid
brings a *default* for each value and rule; the customer may change it within a limit, down to the *baseline*. A
customer also has processes of its own, such as an intake, built from those of Aidrid. Contrast with *technical
process*. (D97)

**Chain.** A request and everything that comes from it. Limits and escalation points pause the affected chain, not the
whole change; only a used-up budget pauses all new runs of the change. (D35, D37)

**Change.** The unit of work the disciplines collaborate on, such as a feature, from opening to close. It holds runs,
human drafts, interactions, reviews and deltas against current truth. Not the same as a *change request*. (D8, D9, D25)

**Change branch.** The git branch of one change, off the collecting branch; its accepted zone. (D61)

**Change owner.** The one person responsible for a change: who opened it or confirmed its proposal. Sets the autonomy
mode, budget and priorities within the change, and resumes or abandons it, and by default closes it. A *deputy* steps
in when the owner is absent. (D32, D89)

**Change request.** The git host's request to merge one branch into another (a pull or merge request), as repo-defaults
uses the word. A change is closed through a change request; the two words are not interchangeable.

**Channel.** One place in the Exchange Space where people talk or track work: a ticket system, a chat, a wiki. A
channel carries conversation; it holds no truth. Each channel has an *audience*. (D76)

**Close.** The step that brings a change's accepted deltas into current truth at once, through a change request into
the collecting branch. By default the change owner closes. It is always a person, and only after the *close
gate*. (D26)

**Close gate.** The conditions for closing: every artifact accepted, none stale, every finding has a disposition, no
open question, request or proposal, the change is not paused, and any change that has to close first is closed. (D26,
D29, D89, D99)

**Closer.** The person who closes a change because the settings name their role for it, or who stands in for that role.
Contrast with *deputy*. (D26, D51)

**Collecting branch.** The branch where current truth collects: `develop` (or `draft` in a documentation repository).
`main` holds releases only. (D61, repo-defaults DEF-004)

**Command.** A fixed word or a button with which a person operates the system, recognized by the gateway by exact
match, without an agent. There are seven: `answer`, `confirm`, `decline`, `pause`, `request`, `status`, `help`.
Contrast with *conversation*. (D86)

**Control repository.** The Aidrid platform's own repository for its internal configuration, such as the provider map
and the list of projects it serves. The only place where internal configuration may be stored; never part of a project
repository. Project-specific configuration lives in *project configuration* instead. (D79)

**Conversation.** A person and an agent talking in one thread of a channel. The whole conversation is one run, which
can read and reply but writes nothing; only an outcome that a person confirms becomes a record. (D85)

**Coordinator.** A discipline of its own. It receives whatever has no other addressee, attaches it to a change or
proposes one, proposes priorities and spots conflicts between changes. By default it works like a product owner or
scrum master; the customer decides that through its skills. It judges, but only drafts and proposes; the change owner
decides and covers its human role within the change. One per project. (D77)

**Counterpart.** The AI side of a discipline, paired with the human role of the same discipline. The two review each
other's drafts. Not a "teammate": the word names the review relationship. (D4)

**Coverage map.** The team's record of which person holds each discipline, or covers it as stand-in, at most one of
each. A discipline with no person and no stand-in cannot accept anything. (D16)

**Current truth.** The accepted state of all disciplines, in `current/` on the collecting branch. Not the same as
*source of truth*, which is the whole medium. (D8)

**Default.** The value or rule that holds as long as the customer sets nothing else. All are listed, with their limits,
in [DDR-016](../decisions/DDR-016-what-the-customer-decides.md). Not the same as the *baseline*, which nobody can
loosen. (D12, D26, D44, D49, D89, D97, D101 to D106)

**Delta.** What a change adds, modifies or removes relative to its base, the version of current truth it started from.
In git: the change branch's diff against the collecting branch. (D25, D65)

**Deputy.** The person who steps in for a change when its owner is absent, named when the change opens. The owner stays
the owner. Signs as deputy. (D51, D89)

**Design decision record (DDR).** A record of a lasting choice about how Aidrid works. It is part of the concept and
holds however Aidrid is built. Contrast with *architecture decision record*. "Design" means the design of Aidrid here,
not the discipline uxui.

**Direct session.** A person's own assistant in the terminal or IDE, loaded with the skills of a discipline. It has
the rights of the person and is not the AI counterpart; what it helps to write is the person's draft. It records the
external content that it opens, and the draft is then *tainted*. (D50, D87)

**Discipline.** A field of work with a human role and an AI counterpart. Aidrid starts with product management (pm),
requirements engineering (re), user experience and interface design (uxui), architecture (arch), development (dev),
quality assurance (qa), security (sec) and the coordinator. Disciplines form a catalog. (D40)

**Dispatcher.** The control component of the Routing Space, and the only one that starts an agent of another
discipline. One component with three parts: *request handler*, *run queue* and *run handler*. It uses only structured
fields: addressee, priority, inputs, autonomy mode, bounds, audience. Reads no content and holds no plan. (D33, D53,
D78)

**Disposition.** The answer to a finding before signing: *fixed*, *dismissed* with a reason, or *deferred* to a named
change. (D18)

**Escalation point.** A condition that pauses the affected chain of runs and asks a person, in every autonomy mode, for
example a high-severity finding or a scope change. Judged by tooling, never lowered by a run. (D35, D59)

**Exchange gateway.** The AI layer's one contact with the channels: one channel adapter per channel, behind one gateway
that the AI layer uses. Carries messages between channels and the medium, scans what comes in, handles *commands* and
passes the messages of a *conversation* to its run; makes no judgments. (D76)

**Exchange Space.** The channels through which people communicate: tickets, chat, wiki and others. (D1, D76)

**Finding.** A point raised by a review, especially an AI review, that needs a disposition. (D18)

**Home repository.** The repository that holds what belongs to a project as a whole: `.aidrid/` and the records
branches. For a project with one repository, that repository; for several, a dedicated project repository. Contrast
with *member repository*. (D84)

**Human layer.** The people and their roles. Any role may be absent. (D1, D3)

**Inbox.** Each person's list of what needs them, across all changes, derived from the medium and never stored.
The customer may change its order, never hide an item. (D44)

**Independent review, a human signs.** The acceptance rule: whoever reviews a draft is never the one who wrote it, and
a person signs. It does not claim SLSA's two-party review, which needs two persons; a team policy can demand that.
(D13, D19)

**Inherited.** The mark on content that was already on `develop` when the project was connected: scanned, valid as an
input and of the trust level *internal*, but never reviewed. (D98)

**Interaction.** A record of roles talking to each other, of one of five kinds: *question*, *request* (asks for an
artifact, a handoff), *proposal* (to open a change or change scope), *decision*, *notice* (stale, drift, overlap, gaps,
bounds). Addressed to a discipline or a person, within a change or, without one, on `records/unassigned`. (D29, D36,
D83)

**Judgment merge.** Bringing a delta into current truth when it does not apply cleanly; an AI drafts the result and the
discipline's person signs. Contrast with *clean merge*, which needs no new review. (D27)

**Lease.** A time-limited claim on a run, given by the run handler and renewed by the provider while the run works. If
it expires, the attempt counts as lost and the run is ready again, within a limit on attempts. (D79, D81)

**Member repository.** A repository of a project that holds only product branches: a change gets its change branch and
working branches there only if it touches that repository. No records, no configuration. (D84)

**Outbound proxy.** Code of the provider through which all calls of a run to external systems go. It lets only the
systems through that the request names and the list in `.aidrid/` allows, and adds the credentials, which the agent
never sees. (D96)

**Project configuration.** The folder `.aidrid/` in the product branches: all project-specific configuration of
Aidrid, such as the coverage map, team policies, disciplines in use, minimum autonomy modes, default budget, additional
escalation points, the channels with their audiences, the AI services and external systems that may be used, and the
list of security-relevant content. Read from `develop` only, so a change cannot loosen its own rules; holds no
secrets. (D79)

**Provider map.** A file in the control repository that says which agent provider may run which disciplines, with which
models and capabilities (for example, whether it can sandbox a tainted run). Changed only through review; never in a
project repository; the counterpart of the coverage map. The run handler checks every claim against it. (D79)

**Quarantine.** The state of an item whose scan found a `block` finding: no run may read it until a person releases it.
(D57)

**Records branch.** The branch that holds a change's interaction and review records, apart from the product tree:
`records/CH-042` while the change is open, merged at close into `records/closed`, which collects the records of all
closed changes and never merges into `develop`. Requests that belong to no change yet go to `records/unassigned`.
Records are never moved or deleted; only content that must not be kept is removed, and the record stays. A team may
keep the same layout in a separate records repository. (D83; amends D61, D64)

**Request handler.** The part of the dispatcher that reads interaction records and decides whether the work may start.
Its checks: autonomy mode, bounds, demanded inputs, escalations. (D78)

**Restricted change.** A change whose branches and records are all in the restricted repository, for example to fix a
weakness that is not public yet. (D93)

**Restricted repository.** The private repository beside a public project, with a copy of the product branches and
records branches of its own. Holds what only named persons may see. Mandatory for a project with a public repository.
(D93)

**Review.** The examination of an exact version of a draft, never by whoever wrote it. A person reviews the AI
counterpart's drafts; the AI counterpart reviews the person's drafts. *Cross-review*: a review by an isolated run of
the discipline's review capability, before a stand-in signs, before a person signs a draft they asked for themselves,
or for tainted security-relevant drafts. (D4, D15, D38, D70, D91)

**Routing Space.** The AI layer's internal coordination: a blackboard, in which the counterparts work on the shared
medium and the dispatcher, as control component, decides which run starts next. (D33)

**Run.** One sealed plan → execute cycle of one discipline's AI, inside at most one change, by a fresh instance of the
discipline agent; its state lives in the medium. It works on one request and ends with a *run outcome*; a
*conversation* is the exception. Comparable to a task in A2A. (D9, D10, D82)

**Run handler.** The part of the dispatcher that gives runs to providers. It answers claims, checks each against the
provider map, manages leases and follows a run until it ends. (D78)

**Run outcome.** How a run on a request ended: *done*, *waits*, *unfinished* or *declined*. A field of the completion
record, because the dispatcher does not read text. (D82)

**Run queue.** The part of the dispatcher that stores the run records, ordered by the change's priority, then the
task's priority within the change, then arrival. It has no logic of its own: the request handler fills it, the run
handler gives its runs out. (D78)

**Run record.** The queue entry for one run: project, change, discipline, the request it answers, priority,
requirements (trust level, audience, model constraint, external systems) and state. The request itself lives in the
medium; the run record is operational. (D79)

**Sanitization point.** Acceptance: a version that was scanned clean and signed by a person becomes internal for
running, but keeps the mark of its external origin. (D55, D71)

**Shared medium.** The git repository that both spaces read and write; the source of truth. (D2, D5)

**Settings approver.** A person who signs a change to the *project configuration*, which belongs to no discipline. For a
new external system, sec signs as holder or stand-in. (D39, D51, D96)

**Signature.** A record that a named person, in a named role (holder, stand-in, owner, *deputy*, *closer* or *settings
approver*), accepted an exact version. Authoritative in the repository, whatever the git host shows.
It counts only with a confirmation by the person that no agent can give. (D46, D51, D63, D108)

**Snapshot.** A copy of an item from an external tool, captured into the repository at review, with link, tool version
and hash. What is accepted is the snapshot. (D21, D22)

**Source of truth.** The shared medium as a whole: everything that is true is in it, and only there. (D5)

**Stale.** Said of an accepted artifact when one of its inputs has a newer accepted version than the one it was built
on. Calculated from the versions, never stored. Its change cannot close until someone has checked it again and a person
has signed, also when the result is "still holds". (D20)

**Stand-in.** The person named in the coverage map to sign for a discipline that has no person of its own, after an
isolated AI cross-review, or for a holder who is absent. At most one per discipline. Not a "delegate". (D14, D16)

**Surface.** A way for a person to see and write to the medium: an assistant in the IDE or CLI, a web view, a channel
such as chat or tickets. Surfaces hold no state. (D43, D45)

**Taint, tainted.** The mark on content that external content reached, carried along declared inputs. A tainted run
gets narrowed capabilities. A run that may reach an external system counts as tainted from its start. (D54, D56, D96)

**Technical process.** What agents and the system do, such as handing out a run or marking an artifact as stale. The
same for every customer, except for the values that the customer sets. Contrast with *business process*. (D97)

**Trust level.** One of *internal*, *agent* or *external*, carried by every item: where it comes from and what it may
cause. Contrast with *audience*. (D54)

**Working zone.** The part of a change that holds drafts before review. In git: one working branch per person and per
AI counterpart. A run's drafts reach the counterpart's working branch through its attempt branch. (D7, D61)
