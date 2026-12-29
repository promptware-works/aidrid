# Aidrid — implementation notes (draft)

- Status: draft, 2026-12-29. How the [concept](../concept/vision.md) can be built. Nothing is implemented. These notes
  also hold what was a separate proposal on running agents by pull.
- Marks: **decided** = the maintainer decided it; **recommended** = Claude's recommendation, not yet accepted; **open**
  = still to settle. D-numbers refer to the concept, HUC, AUC and SUC to [how it works](../concept/how-it-works.md).
- Figures: pages of [implementation-notes.drawio](figures/implementation-notes.drawio), which is the file to edit; the
  images are exported from it. The components are in figures 2a and 2b of the concept.
  [Notation](../concept/figures/README.md).

## 1. Goal

Start runs on demand, in priority order, on the team's own runtimes, without a component that has to know at every
moment which runtime is alive. A lost runtime must not lose work, and nothing may stop silently.

## 2. Platform and projects

- **Decided.** Designed for several projects, run isolated for now: one Aidrid installation per project, with its own
  dispatcher, exchange gateway, providers and control repository. The seams for a shared platform are kept from the
  start: every record and run record carries a project id, the run queue is partitioned by project, and a provider
  entry can name the projects it serves. Then a shared platform is a deployment choice, not a redesign.
- **Recommended.** The control repository is a git repository with protected branches, so changes to it are reviewed
  and keep their history. It also lists the projects the platform serves, with references to their credentials, not the
  credentials themselves.

## 3. Components

**Decided:** the dispatcher is one component with three parts (D78), and runs are handed out by pull (D79), as CI
runners and workflow engines do it. Whether the three parts run as one process or several is an implementation choice.

| Component | Does | Does not |
| --- | --- | --- |
| Request handler (dispatcher, in) | checks each request: autonomy mode, bounds, demanded inputs, escalations, audience, external systems; writes run records; cancels | read content |
| Run queue (dispatcher, store) | keeps run records in order | have logic of its own |
| Run handler (dispatcher, out) | answers claims, checks each against the provider map, manages leases and attempts, completes runs, promotes attempt branches | pick a provider, start agents |
| Agent provider | claims runs it may run, starts a fresh instance for each, renews the lease, completes the run, holds the outbound proxy | widen its own map entry |
| Agent instance | reads its inputs, drafts, writes records | outlive its run, start another discipline |

Only the dispatcher and the exchange gateway run all the time. A new change starts with the coordinator's first run,
which the dispatcher queues when a person opens the change (D12).

Many writers of records feed the queue, and several providers compete for its runs. *Fan-out* and *fan-in* keep their
narrower meaning: one run starts several, or waits for several.

## 4. Run record and provider map

**Run record.** The fields follow from decisions, their form is recommended:

| Field | Example |
| --- | --- |
| id, project | `R-17`, `shop` |
| change, discipline | `CH-042`, `arch` |
| request | pointer to the interaction record in the medium |
| priority | the change's, then the task's within the change, then arrival |
| requirements | trust level (`clean` / `tainted`), audience, model constraint (for a cross-review, if team policy requires it: `not: <authoring model>`), external systems named in the request |
| budget | amount set aside for this run |
| concurrency key | `CH-042:arch/architecture.md`: at most one running run per key |
| state | `waiting`, `ready`, `running`, `done`, `failed`, `cancelled` |
| outcome | once the state is `done`: done, waits, unfinished or declined (D82) |
| lease | holder, expiry, attempts used |

The state says where the run is, the outcome how its work ended. A run that ends as *waits* has the state `done`.

**Provider map.** **Decided:** a reviewed file in the control repository, the counterpart of the coverage map. All
providers are internal, so what they may run is static; only their availability is live, and leases show it. The format
is recommended:

```yaml
providers:
  - id: p1
    projects: [shop]
    disciplines: [arch, sec]
    models: [model-a, model-b]
    sandbox: true        # can enforce narrowed capabilities for tainted runs (D56)
    max_parallel_runs: 2
  - id: p2
    projects: [shop]
    disciplines: [dev, qa]
    models: [model-a]
    sandbox: false
    max_parallel_runs: 4
```

A claim succeeds only if the entry covers the run's discipline and meets its requirements: a tainted run needs
`sandbox: true`, a model constraint needs a model that is not excluded, and the service that runs the model must be
allowed to see the run's audience (D95).

**Decided.** Several providers may list the same discipline. There is no primary and no ranking: every allowed provider
competes, and the first with free capacity claims the run. This gives load balancing and failover. `max_parallel_runs`
caps each provider; the run handler enforces it by counting leases. A conversation that waits for a person does not
count.

## 5. Handing out a run: re hands over to arch

![Figure 1a: handover from re to arch, one repository](figures/implementation-notes-1a-handover-one-repo.png)

Figure 1a: handover from re to arch, one repository.

![Figure 1b: handover from re to arch, several repositories](figures/implementation-notes-1b-handover-several-repos.png)

Figure 1b: handover from re to arch, several repositories. Drafts go to the member repository the work belongs to,
records only to the home repository.

1. The re run hands in its draft and, with its completion, a request addressed to (CH-042, arch). The request points to
   the exact versions of the re artifacts. The instance ends.
2. The request handler checks the request (SUC-02). If all is clear, it writes run record R-17 with the state `ready`.
3. P1 has free capacity and claims the highest-priority ready run it may run. The run handler checks the claim against
   the provider map, not against P1's own statement. P1 holds a **lease** and renews it while it works.
4. A fresh arch instance gets the request, its inputs and the definition of its discipline, narrowed if tainted. It
   drafts on its attempt branch `run/CH-042/R-17/a1`.
5. The draft is pushed first. Then one commit on the records branch holds all records of the run and its completion,
   which names the attempt and its head commit in each repository.
6. The run handler completes R-17 and promotes the attempt branch to `work/CH-042/ai-arch`. If this last step is lost,
   reconciliation finds the completion and does it.

If P1 crashes, the lease expires and R-17 is `ready` again (SUC-01). If no provider may run arch, R-17 waits, and after
a timeout the change owner gets a notice.

**Two stores.** The request is the truth and the audit trail; it stays in the medium for good, only its status changes.
The run record is operational and can be rebuilt from the requests that are not done and not cancelled. Losing the
queue loses no truth.

**Not taken.** A broker to which providers publish what they can start, and from which the dispatcher picks one. That
is service discovery and needs a live registry. Pull with leases does without it; the price is that the dispatcher
states requirements but does not choose the provider.

## 6. States of a run and attempts

![Figure 2: lifecycle of a run record](figures/implementation-notes-2-run-lifecycle.png)

Figure 2: lifecycle of a run record. The states are the same for one repository and for several, because a run record
lives in the run queue.

- **Decided.** Each attempt writes its own branch (D81). Pushes to several repositories do not land together, so an
  attempt whose lease expires can leave half its work pushed. The next attempt starts clean; the branches of other
  attempts are never read. This holds for one repository too.
- **Decided.** Records and completion go in one commit. Otherwise an attempt that expires after writing a request would
  already have started work, although the attempt never counts.
- **Recommended.** Attempt branches have their own namespace, `run/CH-042/R-17/a2`, because git does not allow
  `work/CH-042/ai-arch` to be both a branch and a folder of branches. Promotion is a fast-forward to a recorded commit,
  so it can be repeated after an interruption.
- **Recommended.** Cancelling a running run (HUC-06): the run handler refuses the next lease renewal and rejects its
  completion, so its attempt never counts. Pausing a change: the run handler hands out no more of its runs.

## 7. Records in git

One file per record, for example `CH-042/interactions/I-0107.md`. The format is recommended:

```markdown
---
id: I-0107
kind: request
project: shop
change: CH-042
from: {discipline: re, actor: ai-re, run: R-16}
to: {discipline: arch}
status: open
priority: 2
alters: [arch/architecture.md]
refs: [re/requirements.md@3f2a9c1]
must_be_accepted: [re/requirements.md]
external_systems: []
created: 2026-12-29T10:14:00Z
---
Derive the architecture for REQ-31 from the accepted requirements.
```

The front matter is structured and is all the dispatcher reads. The body is content, for the arch run only.

- **How the dispatcher learns of a record. Recommended:** the writer, always Aidrid's own code, tells the dispatcher
  after the push. Because such a notice can be lost, and someone may commit a record with plain git, the dispatcher
  also fetches every open records branch regularly and compares it with the last commit it processed. A run record is
  keyed by the record id, so a duplicate notice creates no second run.
- **Open.** A push event from the git host instead of the notice, with the same regular fetch as safety net. Then no
  writer needs to know the dispatcher. In figures 1a and 1b the agent itself sends the notice, which is wrong in either
  case: the sender is at most the tooling around it.
- **References name the repository. Recommended:** for example `backend:api/spec.yaml@3f2a9c1`. Exact versions, stale
  and the delta then work across repositories; the delta is one diff per member repository.
- **Why each open change has its own records branch:** writers of all changes would otherwise race on one branch. The
  global branch must not be named `records`, because git cannot hold `records` and `records/CH-042` as branches at
  once.
- **Concurrent writers. Recommended,** to be confirmed by a test: a push succeeds only if the branch has not moved, so
  a rejected writer fetches, replays its commit and pushes again after a short random wait. Every write is a new file,
  so the replay never conflicts: record ids need no shared counter (for example time-sortable unique ids), and status
  changes are new files instead of edits.
- **Attaching a request from `records/unassigned`. Recommended:** the tooling commits a copy to the change's records
  branch with a pointer to the original, and sets the original's status to `attached: CH-042`.
- **Where records can be seen.** They stay out of the product tree and its releases, but not out of the repository: in
  a public repository they are public, and a normal clone fetches them. A team can keep the same layout in a separate
  records repository; what must stay confidential in a public project goes to the restricted repository (D93).

## 8. Closing a change

![Figure 3a: close of a change, one repository](figures/implementation-notes-3a-close-one-repo.png)

Figure 3a: close of a change, one repository. A failed merge leaves the change open.

![Figure 3b: close of a change, several repositories](figures/implementation-notes-3b-close-several-repos.png)

Figure 3b: close of a change, several repositories.

- **Decided.** The product work is merged into `develop` in each member repository the change touched, in an order
  declared in the change (for example infrastructure, then backend, then frontend). The records close last, so they
  never claim more than happened (D84).
- **Recommended.** `records/CH-042` merges into `records/closed` with a close record that lists the merge commit of
  each member repository. `records/closed` starts as a branch without product files, each records branch starts from
  it, and each change has its own folder, so these merges do not conflict.
- **Recommended.** Git has no atomic merge across repositories. Nothing is rolled back: a close that stops halfway is
  shown as partly closed and resumed. A team that cannot accept the short window in which one repository has merged and
  another has not needs feature flags or a single repository.

## 9. Security

The rules are in the concept (sections 2.15, 2.20 and 2.21). For the implementation, **recommended:**

- Each provider has its own identity and credential, revocable on its own.
- A change to the provider map is reviewed by the platform's maintainers, not by a project's roles. Product developers
  have no write access there.
- An instance gets short-lived credentials for its run: read its inputs, write its attempt branch. Its records are
  committed by the provider's tooling. In a project with several repositories it can write only where its change does.
- Branch protection allows only Aidrid's tooling identities to push to `records/*`, and only merges at close into
  `records/closed`. A required check rejects a record commit outside its change's folder (OP11).

## 10. Storage of the run queue

Run records change by the second, so git is the wrong store for claims and leases. **Recommended:** a database table
with row locks and reads that skip locked rows. It gives atomic claims, ordering by priority and concurrency keys in
one query. A plain message queue with a visibility timeout gives leases, but ordering by change and task priority is
harder there.

## 11. Order of building

**Recommended:**

1. One provider, two disciplines (re → arch), queue in a database table; leases and attempts.
2. Provider map with several providers; claims checked against it; notices through the exchange gateway.
3. Waiting for answers and for several runs (fan-in), because questions between disciplines rely on it.
4. Providers that can sandbox, with the outbound proxy; tainted runs routed only to them.
5. Cancellation when a request is replaced or withdrawn; priority inheritance across changes.

## 12. Prior art reused

- *Competing consumers* (Hohpe and Woolf, *Enterprise Integration Patterns*, 2003): several consumers take messages
  from one channel; each message is processed once.
- CI runners that register with labels and pull jobs that ask for those labels.
- Workflow engines whose workers poll task queues and hold work with a timeout.
- Controllers that watch a store and periodically resync.

## 13. Open

1. Values: lease length, renewal interval, timeout when no provider claims a run (OP5).
2. The exact formats of the provider map, the run record and the interaction record.
3. Long runs: saving intermediate states and going on after a crash (OP12).
4. Two runs of the same counterpart in one change, where the second cannot fast-forward (tied to the concurrency key).
5. When attempt branches that do not count are removed, at close or later.
6. Priority inversion: whether a blocking run in a low-priority change inherits the higher priority.
7. Ordering across projects, if one platform serves several: a priority per project, a fair share, or capacity reserved
   per project. Not needed while each project has its own installation.
8. How a review merge brings in only what was signed (D63). One working branch per counterpart moves forward with
   every finished run (section 6), so a later commit contains earlier drafts that nobody has signed. One branch for
   each request would avoid it (OP16).
9. How content that must not be kept is removed from a record, although git keeps old versions and signatures point to
   commits (D83, OP16).
