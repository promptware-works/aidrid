# Aidrid — how it works

- Status: accepted by the maintainer on 2026-12-29, together with [concept 2.1](vision.md), and amended the same day
  with the [decision records](../decisions/README.md). It describes the processes of the concept step by step. The
  records and the concept say what holds (D-numbers); this document shows how it plays out. If they ever differ, the
  records win, then the concept.
- Terms: [glossary](glossary.md). How it is built: [implementation notes](../implementation/implementation-notes.md).
- Figures: pages of [concept.drawio](figures/concept.drawio); [how the figures are drawn](figures/README.md).
- The use cases and figures show the defaults; what a customer may change is in
  [DDR-016](../decisions/DDR-016-what-the-customer-decides.md).
- Disciplines, days and names in the use cases are examples. Defaults and starting values are not based on evidence;
  use will calibrate them (OP5).

## 1. Business processes and technical processes

![Figure 0: business processes and technical processes](figures/concept-0-business-and-technical-processes.png)

Figure 0: business processes and technical processes.

This document describes the processes that Aidrid brings. A business process is what people do; a technical process is
what agents and the system do (D97).

| | Business process | Technical process |
| --- | --- | --- |
| Who acts | people | agents, dispatcher, gateway, tooling |
| For example | open a change, review and sign, close a change | hand out a run, mark as stale, recover a lost run |
| Same for every customer? | Aidrid brings a default; the customer may change it within a limit, down to the baseline | yes, except for the values that the customer sets |
| Changed by | the customer, with settings in `.aidrid/` and the skills of the disciplines | a new version of Aidrid |

All settings, with their defaults and limits, are in
[DDR-016](../decisions/DDR-016-what-the-customer-decides.md).

**A customer also has processes of its own,** such as an intake. They appear here only as examples, and marked as such.
The processes of Aidrid know no step of them, no phase, and no discipline by name except the coordinator and, in the
security rules, sec. Where a role is needed, the settings name it. A process of the customer adds no mechanism; if one
cannot be built from those of Aidrid, a building block is missing.

**Example only:** "Requirements start only after the intake is approved, and every design needs a security approval":

| Step of the customer | Process of Aidrid |
| --- | --- |
| an order arrives | a marked ticket opens a change (HUC-02) |
| the intake is approved | review and sign the readiness report (HUC-05) |
| only then requirements | the request to re waits for that report as an accepted input |
| security approves the design | sec is set as a second reviewer (HUC-05) |
| delivery | close the change (HUC-07) |

**All use cases** are sorted by who starts them, because the starter also decides the rules that apply. HUC are business
processes, AUC and SUC are technical:

| Kind | Started by | What applies |
| --- | --- | --- |
| **HUC**, human use case | a person | the rights of the person; may confirm and sign |
| **AUC**, AI use case | an agent, inside its run | only drafts and records; may never sign or start another discipline itself |
| **SUC**, system use case | the system: dispatcher, gateway, tooling | fixed rules; never judges content |

| People (section 3) | Agents (section 4) | System (section 5) |
| --- | --- | --- |
| HUC-01 start and connect a project | AUC-01 work on a request | SUC-01 recover a lost run |
| HUC-02 create a ticket | AUC-02 ask another discipline | SUC-02 pause at a limit or an escalation point |
| HUC-03 send a message | AUC-03 hand work over | SUC-03 an input changes |
| HUC-04 answer a question | AUC-04 review a draft | SUC-04 warn of overlaps between changes |
| HUC-05 review and sign | AUC-05 propose a change or escalate | SUC-05 hand out a run |
| HUC-06 pause, redirect or cancel | | |
| HUC-07 close a change | | |

An exchange can have two sides. An agent's question to a person is started by the agent, but HUC-04 describes the side
of the person, who answers.

## 2. From a channel to a record

There are many ways in, but only one form: a record in the medium. The dispatcher reads only records; the one exception
is the gateway's signal to open a conversation, which can start only a read-only run (HUC-03). The exchange gateway
turns a person's request in a channel into a record by five rules:

1. **Not every signal.** An explicit request to the AI layer (a label, a form, a command) becomes a record directly,
   linked to its source. A request that comes out of a conversation is drafted by the AI and becomes a record only
   after a participant confirms it (D30). Ordinary chat stays in its tool.
2. **Which change.** The gateway finds it from the ticket's parent or label, or from the chat thread mapped to the
   change. If no change is known, the request goes to `records/unassigned`. A ticket marked by a team member opens a
   change directly (HUC-02); anything else goes to the coordinator, who attaches it to a change or proposes one.
3. **Whose record.** The author is the person, mapped from the channel identity to a team member through an
   authenticated mapping, never a display name. The committer is the gateway's own identity (D66).
4. **External content.** What comes from outside the team is scanned, taints what it reaches, and is quarantined if the
   scan blocks it (D57).
5. **Answer.** The gateway answers in the channel with the record id.

A later edit in the channel becomes a new interaction, not a change to the record. A request without a change ends as
`attached`, with the change it went to, or as `declined`, with the reason.

From the moment a record exists, all ways in are handled the same way.

## 3. Use cases of people

### HUC-01: Start the system and connect a project

![Figure 4: HUC-01, start the system and connect a project](figures/concept-4-huc-01-start.png)

Figure 4: HUC-01, start the system and connect a project.

A person starts this, once for each project. It ends when the project is ready for its first change, whatever that
change is about.

- After the first start, at least the dispatcher, the coordinator and the exchange gateway are initialized and callable
  in the AI layer.
- The coordinator is an agent, not a service, so it is callable only if a provider may run it. The minimum is
  therefore: dispatcher, exchange gateway, control repository and one provider whose map entry covers the coordinator.

1. **Install the platform.** A platform maintainer runs a setup command. It creates the control repository and the
   provider map, and starts the dispatcher, the gateway and the first provider. This is code, not an agent (principle
   7).
2. **Connect the project.** The setup proposes `.aidrid/` as a change request: disciplines, coverage map, channels and
   identity mapping, taken from default values and from what it finds in the repository. The project maintainer reviews
   it and merges it into `develop`. The setup then creates the branch for requests without a change.
3. **Check.** The dispatcher queues a test run of the coordinator, which replies in the connected channel. If that
   works, the whole way works, and the project is ready.

From here on, any team member can open a change, unless the settings restrict it (D12). Nothing starts by itself.

**Who may approve step 2?** The coverage map does not exist yet, so Aidrid cannot know. Whoever may merge into
`develop` on the git host may approve it. From the merge on, the coverage map applies.

**An existing code base.** The same three steps apply. The differences are small:

- The setup changes no existing file. It only adds `.aidrid/` and names what it could not find out.
- What is on `develop` at that moment becomes the starting state, recorded with its exact commit. It is scanned and
  marked `inherited`: valid as an input and internal, but never reviewed. What the scan blocks is quarantined.
  Otherwise either nothing could start, because no input is accepted, or old content would look as if someone had
  signed it.
- `inherited` goes away piece by piece, when a change touches something and it is reviewed.

**The intake is a process of the customer, not setup.** For Aidrid it is an ordinary change, often the first one. Its
results, such as the list of open questions and the readiness report of the intake brief, are artifacts and are signed
like any other. So "who approves the end of intake" needs no rule of its own: it is the person who signs the readiness
report, and the customer's settings say who that is. Whether an existing code base is surveyed completely or only where
a change touches it is also the customer's choice.

### HUC-02: Create a ticket for the AI layer

![Figure 5a: HUC-02 and HUC-03, from a ticket or a message to a change](figures/concept-5a-huc-02-03-ways-in.png)

Figure 5a: HUC-02 and HUC-03, from a ticket or a message to a change.

1. A team member marks a ticket for Aidrid, for example with a label. An unmarked ticket starts nothing.
2. The gateway checks who marked it and writes a record: to the change, if the ticket names one, otherwise to
   `records/unassigned`. It answers in the ticket with the record id.
3. If no change is known, the marked ticket opens one directly, without another confirmation. By default any human
   role may open a change (D12), and the person who marked the ticket owns it (D32).
4. The coordinator's first run in the change looks for overlaps. Only if it wants to split the change, merge it with
   another or attach it to one does it write a proposal, which a person confirms.
5. The ticket stays a view of the change. A later edit there becomes a new interaction.

Which work gets a ticket is up to the customer. As advice: when it has an owner, lasts beyond one exchange or needs a
person's decision; otherwise a record that refers to the change is enough (principle 4).

In a public repository, an outsider's ticket starts nothing until a team member marks it. The mark gives authority to
start; the text stays external and taints what it reaches (D57).

### HUC-03: Send a message to the AI layer

![Figure 5b: HUC-03, what the gateway does with a message](figures/concept-5b-huc-03-message.png)

Figure 5b: HUC-03, what the gateway does with a message. Figure 5a shows how a message can lead to a change.

Most messages are not commands. A person asks something, gives feedback, passes on information or thinks aloud. The
gateway may not judge content, so it only looks at what is certain without reading the text: who sent the message, in
which thread, and whether it is a fixed command. The agent that is addressed works out what the person means.

| Message | Handled by |
| --- | --- |
| Fixed command | the gateway, mechanically |
| Free text addressed to Aidrid, in the thread of a discipline in a change | a conversation with that discipline |
| The same, while a question that this person may answer is open there | the gateway asks "Is this your answer?", and if several are open, to which one (HUC-04); if it is none, a conversation with the discipline that asked |
| Free text addressed to Aidrid, anywhere else | a conversation with the coordinator |
| Not addressed to Aidrid | nobody; it stays in the chat (D30) |

Who may answer is in HUC-04: the holder, the stand-in once asked, or the person the question was reassigned to. For
anyone else, also the change owner who was only told about it, free text there opens a conversation.

Free text in a discipline's thread goes to that discipline without the coordinator.

**A conversation changes nothing; only its confirmed outcome does.**

![Figure 5c: HUC-03, a conversation and what follows from it](figures/concept-5c-huc-03-conversation.png)

Figure 5c: HUC-03, a conversation and what follows from it.

1. The person writes. The agent reads the medium and replies in the thread, citing the artifacts it relies on. It can
   read and reply, but it cannot write a draft or start another discipline.
2. They go on as long as it helps. The whole conversation is one run. The same agent instance stays available between
   messages and still knows what was said and read.
3. When something should follow, the agent says so and drafts the record: "Shall I record this as a request to arch?"
4. The person confirms, corrects or declines. Only a confirmed outcome becomes a record, and only a record starts work
   (D30, D53).

| The person | For example | What the agent does | Possible outcome |
| --- | --- | --- | --- |
| asks | "Why two databases?" | answers from the artifacts | usually none |
| consults or thinks aloud | "What if we split the service?" | names options and consequences | decision or request |
| gives feedback | "The draft ignores offline use" | says how it understands it | request to change the draft |
| informs | "The customer moved the date to March" | says what it affects | request to each discipline affected; none if nothing is |
| wants work done | "Add rate limiting" | drafts the request | request |

**Rules for conversations:**

- The person does not have to say which kind of message it is, and the agent may be wrong about it. A wrong guess costs
  one reply, because nothing happens without confirmation.
- No run uses the chat as an input. What later work needs must be in the confirmed outcome.
- An outcome that nobody confirms gets one reminder and is then not recorded. Silence is never an agreement.
- Feedback does not replace a review. The reviewer still signs or asks for changes (HUC-05).
- Replies count towards the budget of the change. A conversation itself never keeps a change from closing; an open
  request that came out of it does.
- A conversation leaves no record of its own. The outcome links to the thread; without an outcome nothing is written to
  the medium.

**One run per conversation, not per message.** A new run for each message would read the artifacts again, start slowly
and lose the reasoning behind its earlier replies. That costs too much and is not a conversation. So:

- The dispatcher starts the run once and checks the provider map and the budget then. After that, the gateway passes
  each message straight to the running instance.
- While the person thinks, the instance waits. It uses no model time and does not count towards `max_parallel_runs`.
- It ends when nobody has written for a while (default 30 minutes, D104), or when its budget is used up.
  A later message opens a new run, which first reads the thread.
- It holds nothing that matters: the text is in the thread, the outcome in the medium. So it is not a long-lived agent
  (principle 8), and losing it costs only a restart.

This differs from an agent's question (HUC-04). There the person may answer days later, so the asking run ends.

**How the gateway recognizes a conversation.** The dispatcher does not forward messages. It starts the run and tells
the gateway which one it is; the gateway forwards. It works by place, never by content:

- **One thread is one conversation.** The conversation ID stands for the channel and the thread, for example Slack,
  thread 1723. The same thread always gives the same ID, so there is nothing to guess.
- **A conversation opens** when a team member addresses Aidrid: by mentioning it, by a direct message or by a button. A
  message that does not address Aidrid opens nothing, in any tool.
- **While it is open,** the person who opened it goes on without mentioning Aidrid again. The agent sees what other
  team members write in the thread, but replies to them only when they address it. What outsiders write reaches it only
  as external content (D57), and it does not reply to them.
- **At most one run per conversation is active.** If two messages arrive at once, only one run starts.
- **After the run has ended,** a new message that addresses Aidrid in the same thread continues the same conversation,
  with a new run.
- A Slack thread and a Teams thread are two conversations, even about the same topic. They are not merged; their
  outcomes meet in the medium.

**Three paths, one door.**

![Figure 5d: HUC-03, the paths from a person to the AI layer](figures/concept-5d-huc-03-paths.png)

Figure 5d: HUC-03, the paths from a person to the AI layer.

| | 1. Channel | 2. Direct session | 3. Inbox |
| --- | --- | --- | --- |
| Where | team chat, ticket | terminal, IDE, chat session with an agent | IDE or web view |
| Good for | short exchanges the team should see | long, deep work on one topic | answering, reviewing, signing |
| Gateway | yes, for every message | no | no |
| Agent started by | the dispatcher | the person | none needed |
| The agent can | read, reply, draft an outcome | also write drafts, while the person watches | – |
| Which change | from the thread; none is possible | from the branch the person works on; none is possible | from the item; the inbox covers all changes |
| Cost counts towards | the budget of the change | the person's own tool | – |
| Gets into the medium | the confirmed outcome | what the person commits | the person's record |

A person may choose any path, because talking has no effect on any of them. What counts is the door to the medium, and
it is the same for all: a record or a draft, with an identified person as its author. The gateway is needed only where
a channel must be translated into the medium.

**Does a path need a change?** Talking does not, on any path (D11). Entering the medium does:

- **Channel.** In a discipline's thread the change is known. Anywhere else the person talks to the coordinator, without
  a change; the outcome attaches to a change, proposes one or goes to `records/unassigned`. The cost of such a
  conversation counts towards a team budget (DDR-016), not towards a change.
- **Direct session.** On a working branch the change is known. Without one, the person can explore freely. A draft
  always belongs to a change, so before the first draft is committed the person picks a change or opens one, which the
  IDE allows (D12, concept section 2.14). A request without a change goes to `records/unassigned`.
- **Inbox.** It shows everything that waits for the person, across all changes (D44). The customer may change the
  order, but nothing is hidden. Each item brings its own change. Items without one, such as a proposal to open a
  change, come from `records/unassigned`.

**A direct session** is the person's assistant (D50), loaded with the skills of a discipline from the repository:

- The person starts a new instance; they do not join one that is running. No agent runs all the time and waits for
  visitors (principle 8). The discipline's definition is shared, the instance is the person's own.
- Nobody can talk to a run that is working on a request. What was said would change its result, but would not be among
  its recorded inputs. To influence it, a person pauses the change or supersedes the request (HUC-06).
- To continue a chat conversation in the terminal, the person starts a direct session that reads the thread.
- It has the rights of the person, never more, and it is not the discipline's AI counterpart.
- What it helps to write is the person's draft. So the AI counterpart reviews it in a separate run that has not seen
  the session, and the author resolves the findings. Who signs follows from the coverage map: the author, if they hold
  the discipline or stand in for it; otherwise its holder or stand-in, after a review of their own (D15).
- It cannot start another discipline. For that, the person commits a request, and the dispatcher takes over.
- The rule that only the dispatcher starts an agent of another discipline (D78) concerns runs. It does not stop a
  person from opening a session.
- The price: the team does not see the session, and the provider map and the budget of the change do not apply to it.
- Which tools and models may be used for it, because content leaves through them: section 6.
- The session records the external content that it opens, such as a customer's ticket. The draft is then tainted like
  any other (D54, D70). The session itself keeps the rights of the person; this is part of the residual risk (concept
  section 2.18). It cannot sign: that needs a confirmation that no agent can give (D108).

**How a direct session starts, and how it relates to a change.**

![Figure 5f: HUC-03, a direct session in a change](figures/concept-5f-huc-03-direct-session.png)

Figure 5f: HUC-03, a direct session in a change.

1. The person starts it with a command in the terminal or the IDE, naming the discipline and, if there is one, the
   change. For example: "start a session as arch in CH-042".
2. The command loads the discipline's definition, the same one the AI counterpart uses, from `develop`. With a change
   it also opens the person's working branch and gives the session the change's artifacts and records.
3. They talk and write. The person commits what should count, as author.
4. The commits and records are the handover. From here the dispatcher takes over, for example with the review.

| | In a change | Stand-alone |
| --- | --- | --- |
| Good for | drafting or changing an artifact | exploring, asking, preparing an idea |
| Reads | the change and `develop` | `develop` |
| May commit | drafts to the person's working branch; records of the change | a request to `records/unassigned`; no draft |
| Becomes the other | – | when the person picks or opens a change; the session goes on |

- **The dispatcher does not start it.** The dispatcher hands out work that waits for a free provider. Here the person
  is present and uses their own tool and account, so there is nothing to queue or to hand out.
- **Taking over a request.** If a request to the discipline is open, a run and the person could both work on it. So the
  person can take it over, which is recorded in the request. The dispatcher then starts no run for it and cancels one
  that has started. Without this, nothing is overwritten, because each has a working branch, but the work is done
  twice.
- **Who may start one.** Any team member, for any discipline. The session gives no rights: who signs the draft still
  follows from the coverage map.
- **Without a tool of their own,** a person uses a channel. A session hosted by Aidrid, for example in the web view,
  would need a provider, so the dispatcher would start it. That can come with the web view (D52).

**The other direction: from an agent to a person.**

![Figure 5e: HUC-03, from an agent to a person](figures/concept-5e-huc-03-agent-to-person.png)

Figure 5e: HUC-03, from an agent to a person.

A person may start by talking; an agent may not. An agent always starts with a record, for three reasons: a person's
attention is scarce, the run has usually ended when the person reads it, and nothing gets lost in a chat. A
conversation can follow from the record.

| What the agent has | Record | How it reaches the person | How the person responds |
| --- | --- | --- | --- |
| a question that blocks | question | inbox, and pushed at once | `answer`, or a conversation |
| a question that does not block | question | inbox and daily digest | `answer`, or a conversation |
| a proposal | proposal | inbox and daily digest; pushed if it blocks | `confirm`, `decline`, or a conversation |
| a draft to review | the draft | inbox; a link is pushed if other work waits for it | reviews and signs in the IDE or web view (HUC-05) |
| the result of a request made in a channel | completion of the request | the thread the request came from | – |
| a reply in an open conversation | none | the same thread, at once | goes on writing |

- **Delivery.** The record names a discipline or a person. The gateway posts it in the thread of the
  discipline in this change (D85) and names the person. Without a change it sends a direct message.
- **From a record to a conversation.** The person replies in that thread with free text. If it is not an answer, a new
  run of the discipline opens. It reads the record and the draft it belongs to, because the run that wrote it has
  ended.
- **Notices** from tooling take the same way.
- **Direct sessions** are not used for this. An agent cannot reach into a person's terminal; the inbox there shows what
  waits.

**Commands.** A conversation is talking to an agent. A command is operating the system, like pressing a button.

| | Conversation | Command |
| --- | --- | --- |
| Form | any words | a button, or a fixed word in a fixed form, such as `/pause` |
| Understood by | an agent, which can be wrong | the gateway, by exact match |
| Takes effect | not before the person confirms | at once |
| Needs | a run, so time and budget | no agent |

"Please stop this for now" is conversation: the agent replies and offers the `pause` button. `/pause` stops new runs at
once.

Commands are needed for three reasons. Authority never comes from free text (D53), so a confirmation must be exact.
They work when no agent is available or the budget is used up, which matters most for `pause`. And reading a status
should not cost a run.

| Command | Does | Who may use it | Record |
| --- | --- | --- | --- |
| **Respond to something Aidrid shows** (buttons) | | | |
| `answer` | answers a question, by option or by text | who may answer it (HUC-04) | answer |
| `confirm` | confirms a proposal, a run plan, a notice, the outcome of a conversation or a reply for a public channel (section 6) | the person it is addressed to | the confirmed record, or a decision; none for a reply |
| `decline` | declines a proposal, a run plan, an outcome or a reply | the person it is addressed to | decision; none for an outcome or a reply |
| **Control** | | | |
| `pause` | stops new runs of a change (HUC-06) | any team member by default | decision; the owner is told |
| **Shortcuts** | | | |
| `request` | asks a discipline for work directly, without a conversation | team members | request |
| `status` | state of a change; without a change, what waits for this person, sent privately | team members | none |
| `help` | lists the commands this person can use here | team members | none |

They are the same in every chat and in ticket comments.

**Rules for commands:**

- A command that changes something becomes a record; one that only reads leaves none.
- `confirm` and `decline` work in chat only if the full content fits in the message; otherwise the message is a link
  (concept section 2.14). They refer to one exact version. If it has changed since, the command is refused and the new
  version is shown.
- An unknown or incomplete command is refused with the list of commands. The gateway never guesses.
- If the thread belongs to no change and the command names none, the gateway asks which one. A `request` without a
  change goes to the coordinator, who proposes one.
- Not in chat, only as a link: sign, close, resume, replace or withdraw a request, abandon a change, and change the
  mode or the owner of a change.

By default any team member may pause a change; the customer may restrict this, but the owner always can (D89). Only
the owner resumes it. A pause is urgent, loses no work and can be undone. Resuming starts work and spends budget, and
cancelling discards work, so both need the view of the whole change.

A chat message can only propose a change, not open one (concept section 2.14), so a person confirms it.

What an agent may say in a channel that people outside the team can read: section 6.

### HUC-04: Answer an agent's question

![Figure 6a: HUC-04, a person answers an agent's question](figures/concept-6a-huc-04-answer.png)

Figure 6a: HUC-04, a person answers an agent's question.

1. A run that cannot go on without a person writes a `question` record addressed to that person's discipline and ends.
   Nothing runs while a person thinks.
2. The question appears in the person's inbox, and the gateway pushes it to the preferred channel.
3. The person answers in the inbox or in the channel. The answer becomes a record, authored by the person.
4. When all answers the work waits for are there, the dispatcher queues a new run, which continues from the medium.

![Figure 6b: HUC-04, what happens while a question waits](figures/concept-6b-huc-04-waiting.png)

Figure 6b: HUC-04, what happens while a question waits.

**Ask less.** A person's attention is scarce (principle 3), so a question states whether it blocks:

| Question | The asking run | Delivery | If nobody answers |
| --- | --- | --- | --- |
| does not block (the normal case) | goes on with an assumption, stated in the draft and in the question | inbox and daily digest | the change cannot close while it is open |
| blocks | ends; a follow-up run waits | pushed at once | reminder, stand-in, change owner |

A question blocks only at an escalation point (D35), or when a wrong assumption would waste the work that follows. Each
question names the options, the agent's recommendation and what waits for it, so it can often be answered with one
choice. A run writes all its questions at once.

**While a blocking question waits:**

1. The holder of the discipline gets one reminder. More reminders cost attention and rarely help.
2. Then the stand-in is asked as well. From then on either may answer, and the first valid answer counts. If the holder
   is marked as absent, the stand-in is asked at once. So a discipline with a holder needs a stand-in too (D16).
3. Then the change owner is told. The owner may reassign the question, withdraw it or pause the change, but does not
   answer for a discipline they neither hold nor stand in for. Reassigning starts the waiting time again.
4. Silence is never an answer. No deadline turns an open question into a yes or a no.

The request handler measures the waiting time from the question's record, so a restart loses nothing. Reassigning and
withdrawing are records; reminders are not.

**What counts as an answer:**

- Only the holder, the stand-in once asked, or the person it was reassigned to can answer (D53). A colleague's reply in
  the thread is a comment.
- Choosing an option is recorded directly. A free reply in a channel is recorded after the person confirms that it is
  their answer (D30), because "let me check" is not one.
- For a question that does not block, the answer states whether the assumption holds. If not, the dispatcher queues a
  follow-up run. It reads only this field, not the text.
- The answer is an input of the next run, at its exact version. What it settles goes into an artifact and through
  review (HUC-05). If that artifact belongs to another discipline, that discipline gets a request.
- If the answer is not enough, the next run may ask again, within the limit on rounds (SUC-02).

**Waiting times.** Defaults: a reminder after one working day, the stand-in after two, the change owner after
three. They are not based on evidence. Each customer can change them in `.aidrid/` (D101), and use will calibrate
them (OP5).

### HUC-05: Review and sign

![Figure 7: HUC-05, review and sign a draft](figures/concept-7-huc-05-review.png)

Figure 7: HUC-05, review and sign a draft.

1. A completed draft is promoted to the counterpart's working branch and appears in the reviewer's inbox. If a stand-in
   signs, or the person who signs also asked for the draft (see below), an isolated review by an agent runs first
   (D38).
2. The person sees the delta, its inputs and the findings, for one exact version (D10, D25).
3. They sign, ask for changes, which becomes a request to the discipline, or edit the draft themselves. A signature
   needs a confirmation by the person that no agent can give, for example with a hardware key (D108).
4. Signing writes the signature record and merges into the change branch with a `Reviewed-by:` trailer. If the merge
   would bring in anything that the signature does not name, such as another draft on the same branch, it is refused
   (D63).

Chat can link to the review but cannot sign (concept section 2.14).

#### May the person who requested a draft also sign it?

Yes, but then an agent reviews the draft first, isolated as for a stand-in (AUC-04, D91).

The person who asked for something tends to see what they expected. GitHub therefore does not count the approval of the
person who [gave its coding agent the
task](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/review-copilot-prs). Forbidding it
completely is not possible here: in a team of one, nobody could sign anything, and a holder could not ask their own
counterpart for work, which is the normal case.

| Who asked for the draft | Before the signature |
| --- | --- |
| an agent, or another person | nothing more; the person who signs is independent |
| the person who signs | review by an isolated agent, with one round of fixing |

- *Asked for it* means: wrote the request or confirmed it, also as the outcome of a conversation. Asking for changes
  during a review does not count.
- The signature record says that the same person asked and signed.
- A customer can demand a second person instead, or switch the additional review off for a discipline. For drafts with
  external content that touch security, D70 always holds.
- The price is up to three more runs per draft, mostly in small teams. They are also the ones without a second person.

### HUC-06: Pause, redirect or cancel

![Figure 8a: HUC-06, which action for which situation](figures/concept-8a-huc-06-actions.png)

Figure 8a: HUC-06, which action for which situation.

Pause and abandon act on the whole change; the other three act on one request, and the rest of the change goes on.

| Action | Effect | Who |
| --- | --- | --- |
| **Pause** a change | no new runs; running ones finish | any team member by default, the owner always; only the owner resumes (HUC-03) |
| **Replace** a request | its runs are cancelled; a new request supersedes it | who made it, the holder of the discipline, or the change owner |
| **Take over** a request | its runs are cancelled; the person does the work | a person who wants to do it (HUC-03) |
| **Withdraw** a request | its runs are cancelled; nothing replaces it | as for replace |
| **Abandon** a change | all its runs are cancelled; nothing reaches `develop` | the change owner |

**For all of them:**

- They are exact commands, never inferred from text (D53). In chat only `pause` works; for the others the gateway gives
  a link. Each is a record with the person and a reason, and nothing is deleted.
- Cancelled is a state of runs, not something a person does to a run. A waiting run never starts; a running one is
  stopped and its result never counts. If its completion record is already in the medium, the run is done and its draft
  is simply not reviewed.
- Before the person confirms, they see what depends on the request: its runs, the requests that came out of it and the
  drafts that used its result. Open work that came out of it is cancelled with it, unless the person keeps it.
- What is accepted stays accepted. To change it, a new request is needed, and what was built on it becomes stale (D20).

**Pause:**

- People go on: they can talk, answer, review and sign. A pause stops only runs that work on requests. A conversation
  (HUC-03) can still open, because it changes nothing. Reminders for open questions stop, because nothing waits for
  them.
- A pause does not end by itself. It stays at the top of the owner's inbox, with the person and the reason.
- A paused change cannot close, so that nobody overlooks why it was paused.
- This is the pause by a person. A chain of runs that pauses by itself, at an escalation point or a limit, goes on when
  its cause is settled (D35, D37).

**Redirect** means replacing a request. The new request says what should be different. The new run may read the old
draft as a declared input, so good parts are not lost. The run is a fresh one: it does not carry on the wrong idea.

**Abandon a change:**

![Figure 8b: HUC-06 and HUC-07, the states of a change](figures/concept-8b-huc-06-change-states.png)

Figure 8b: HUC-06 and HUC-07, the states of a change.

1. The owner abandons it in the IDE or the web view and gives a reason.
2. The owner first decides on work that others left in this change, such as a finding deferred to it (D18): each item
   moves to another change or to `records/unassigned`. Otherwise it would disappear silently.
3. All runs are cancelled, and open requests, questions and proposals are withdrawn.
4. The records merge into `records/closed`, as for any change, with the outcome `abandoned`. The reason is often worth
   more later than the drafts.
5. The change branch and the working branches are archived: kept read-only, out of the list of active branches. They
   cannot be deleted, because the records point to exact versions in them. Only content that must not be kept, such as
   a secret, is removed.
6. The gateway reports it in the ticket.

A partly closed change cannot be abandoned, because part of it is already on `develop`. It is closed completely, and a
new change undoes what is not wanted.

An abandoned change is not reopened. A new change can start from its archive, and its drafts are reviewed again. A
change that nobody works on is never abandoned automatically; the owner gets a notice.

The states of a run are in the [implementation notes](../implementation/implementation-notes.md), section 6.

**When the owner is absent.** Only the owner can resume or abandon, and by default only the owner closes. The owner
names a deputy when the change opens. Without one, a role named in the settings can take over the ownership, recorded
as a decision (D32). Which role that is, is the customer's choice; the default is pm (D105).

### HUC-07: Close a change

The states of a change while it closes are in the [implementation notes](../implementation/implementation-notes.md),
section 8.

1. The inbox shows the owner whether the close gate is met: everything accepted, nothing stale, every finding with a
   disposition, no open question, request or proposal, the change not paused (D26), and an order between changes kept
   (SUC-04).
2. The owner, or the role that the customer names for it (D26), closes it on a surface that shows the exact version,
   not in chat. The signature says in which role: owner, deputy or closer (D51). If the named role is absent, its
   stand-in closes, as closer.
3. The tooling merges the product work, in each member repository in the declared order, and the records last (D84).
4. The gateway reports the result in the ticket. If the close stops halfway, the owner sees it as partly closed and can
   resume it.

## 4. Use cases of agents

### AUC-01: Work on a request

![Figure 13: AUC-01, a run from start to end](figures/concept-13-auc-01-run.png)

Figure 13: AUC-01, a run from start to end.

This is what an agent does between the start of its run and its end. The dispatcher has checked before that the run may
start (SUC-02), and a provider has started a new instance.

**What the agent gets:** the request, its inputs in exact versions, the skills of its discipline, and its limits, such
as budget and trust level. It gets no chat history and nothing from earlier runs except what is in the medium.

**What a request says:** what to do, what it may alter, the inputs, which of them must be accepted, and how to
recognize that it is done.

1. **Read and judge.** Can this be done as asked? If information is missing, the agent asks (AUC-02, HUC-04). If it can
   go on with an assumption, it does. If the request belongs to another discipline or cannot be done, it declines.
2. **Plan.** In the mode `approve` the run hands in its plan and ends, because nothing runs while a person thinks.
   After the approval a new run goes on with it (D34).
3. **Work,** on the branch of its own attempt. Helpers of the same discipline are part of the run. Other disciplines
   are reached only through records (AUC-02).
4. **Check its own result** against the request, with the checks of the discipline, such as tests. It writes down its
   assumptions and what it did not check. This is not a review (AUC-04).
5. **Hand in.** The draft is on the attempt branch. The records follow in one commit: completion, questions, requests
   to others (AUC-03) and proposals (AUC-05). Then the instance ends.

**Every run ends with one of four outcomes.** It is a field, because the dispatcher does not read text:

| Outcome | Meaning | What happens next |
| --- | --- | --- |
| **done** | a draft, or "nothing to alter" with a reason | review (HUC-05, AUC-04) |
| **waits** | a blocking question or a plan is open, or an external system does not answer; the draft so far is kept | a new run when the person or the discipline has answered, or after a while (section 6) |
| **unfinished** | its own budget is used up; the draft so far is kept | notice to the owner (SUC-02) |
| **declined** | not for this discipline, or not possible as asked; with a reason | back to the person who asked; if an agent asked, to the coordinator |

A run without an outcome is lost (SUC-01). All this holds for runs that work on a request. A conversation (HUC-03) is
the exception: it reads its thread, leaves no record and has no outcome, and it is not repeated when it breaks off.

**What the agent may do:**

- **Only what the request asks for.** What it notices beside it, it reports (AUC-05), but does not repair on the way.
  Otherwise the reviewer finds alterations that nobody asked for.
- **Read** all accepted content of the project that its audience may see (section 6), but drafts of others only if the
  request names them. Everything it used is recorded as an input, so that SUC-03 works. A run with external content
  reads only its declared inputs (D56).
- **Write** only on its attempt branch, and its records.
- **Reach external systems** only if the request names them and they are on the list (section 6).
- **Never** sign, start another discipline, alter its request, or change a budget, a limit or `.aidrid/`.

### AUC-02: Ask another discipline

![Figure 3: arch asks re through records](figures/concept-3-question.png)

Figure 3: arch asks re through records.

Runs of different disciplines exchange only through records (D80). How arch asks re:

1. The arch run reads the re artifacts it needs itself.
2. If something is missing, it writes all its questions as `question` records, commits what it has and ends.
3. The dispatcher queues a re run, which answers.
4. When the answers are there, the dispatcher queues a new arch run, which continues from the medium.

- **How a clarification ends:** in an answer that cites an artifact, in an amended draft of the other discipline that
  its person reviews, or in an escalation. Two agents do not settle a gap in an artifact between themselves: the
  decision would sit outside the medium.
- **Rounds.** Going back from a question to its asker is allowed, with a limit on rounds. When it is reached, the chain
  pauses and the change owner gets a notice (SUC-02).

### AUC-03: Hand work over to another discipline

The run writes a request addressed to the other discipline, which points to the exact versions of its artifacts, and
ends. The dispatcher does the rest (SUC-05). A worked example is in the [implementation
notes](../implementation/implementation-notes.md), section 5.

### AUC-04: Review a draft

![Figure 14: AUC-04, review before a stand-in signs](figures/concept-14-auc-04-review.png)

Figure 14: AUC-04, review before a stand-in signs.

An agent reviews a draft and writes findings. It never alters the draft and never approves it; a person signs (D13).

| Occasion | Reviewer | Who signs |
| --- | --- | --- |
| a person wrote the draft for a discipline that they hold or stand in for (D15) | agent of the same discipline | the author |
| any other person wrote it (D15) | agent of the same discipline, then the holder or stand-in | the holder or stand-in |
| an agent wrote it, and the holder is missing or absent (D14, D16) | another instance of the same discipline | the stand-in |
| a draft with external content touches security (D70) | agent of sec, in addition | in addition the holder of sec, or the stand-in |
| an agent wrote it, and the holder asked for it (HUC-05) | another instance of the same discipline | the holder |
| an agent wrote it, and an agent or another person asked for it | none; the holder reviews | the holder |

A customer may demand a review by an agent in the last case too, or switch it off in the case before (HUC-05).

**Whether a draft touches security** (D70) is decided by tooling, with a list of paths and kinds of content in
`.aidrid/`. An agent or a person can also mark a draft, but nobody can remove a mark that the list set.

**The review is isolated (D38).** The reviewer is a new instance. It gets the draft, the request and the inputs, but
not the author's plan, assumptions or own checks. Otherwise it would follow the author's line of thought and overlook
the same mistakes. The person who signs sees both.

**What a finding contains:** the place, what is wrong, the rule or input it is measured against, a suggestion, and two
fields for the dispatcher:

| Field | Values |
| --- | --- |
| severity | **high:** must not be accepted this way; **medium:** should be fixed; **low:** a hint |
| relevant to security | yes or no |

The review also says what was checked and what was not. "No findings" is not an approval, and the inbox does not show
it as one.

**What happens with the findings:**

1. A finding of high severity goes to the holder of the discipline first, one relevant to security to the holder of sec
   (SUC-02, section 6).
2. If a person wrote the draft, they get all findings. They decide, if they sign; otherwise the holder or stand-in
   decides (D15).
3. If an agent wrote it, its discipline gets the other findings first, **once and without a person**. A new run fixes
   what is right and gives a reason for the rest. Then the reviewer checks the difference and the open findings.
4. The person gets the improved version with all findings and their history. Before signing, each one is fixed,
   dismissed with a reason, or deferred to another change (D18). An agent can suggest this, but only the person
   decides.

The step without a person costs two more runs. It pays off because a stand-in often does not know the discipline well,
and should not have to spend attention on what agents can settle. If the person asks for more, the limit on rounds
applies (SUC-02).

**A review counts for one exact version (D10).** After an alteration, the difference is reviewed again.

### AUC-05: Propose a change or escalate

![Figure 15: AUC-05, what an agent does with something it notices](figures/concept-15-auc-05-propose.png)

Figure 15: AUC-05, what an agent does with something it notices.

During its work an agent notices something that its request does not cover. It does not act on it, but it does not keep
silent either.

| What it notices | What it writes | Who decides | What waits |
| --- | --- | --- | --- |
| a person must look at this at once | escalation: a blocking question | holder of the discipline; for security, holder of sec | its chain (SUC-02) |
| this change needs something from another discipline, within its scope | question or request (AUC-02, AUC-03) | nobody has to; the usual checks apply | only what builds on it |
| this change should become larger, smaller or different | proposal for the scope | change owner | its chain (SUC-02) |
| something worth a change of its own | proposal for a new change | any person who may open one (D12) | nothing |
| something small | one line in its result | the reviewer sees it | nothing |

**A proposal says** what should be done, why, with the place where it can be seen, how large it is, and what happens if
nobody does it.

**A proposal for a new change:**

1. The record goes to `records/unassigned`, because it does not belong to the current change and must not keep it from
   closing.
2. The coordinator compares it with open changes and with earlier proposals, and joins what belongs together.
3. It appears in the daily digest of the holder of the discipline, never as an interruption. If it is urgent, it is an
   escalation.
4. A person confirms it and becomes the owner of the new change (D32), or declines it with a reason. Without an answer
   it stays open and blocks nothing.

**Against a flood of proposals.** Agents find something to improve everywhere, and a person's attention is scarce
(principle 3). So a run may propose at most three new changes (default, D103), the most important first; the others
become one line in its result. What was declined is not proposed again, unless there are new facts.

**Escalate.** An agent can always raise an escalation, but never lower or suppress one (D59). It states the reason, the
options and its recommendation, as for any question (HUC-04). It also escalates when it is not sure whether it should:
an unnecessary question costs a few minutes, a missing one may cost the change.

**A weakness in a public repository** would be visible to everyone before anyone has fixed it. What happens then:
section 6.

**Settings of the customer for AUC-01, AUC-04 and AUC-05:** the mode, additional reviews, another model for the
reviewer, the number of proposals, and who gets the digest. Everything else is the same for everyone.

## 5. Use cases of the system

### SUC-01: Recover a lost run

System use cases run without a person. A person appears only when the system cannot go on alone.

![Figure 9: SUC-01, recover a lost run](figures/concept-9-suc-01-lost-run.png)

Figure 9: SUC-01, recover a lost run.

1. While a run works, its provider sends the dispatcher a sign of life at short intervals.
2. If it stays away, the attempt counts as lost. The dispatcher does not try to find out why.
3. The dispatcher first looks into the medium. If the run is already completed there, only the last message was lost,
   and the run is done.
4. Otherwise the run is ready again, and any allowed provider can claim it.
5. The new attempt starts from the beginning, with the same inputs, on a branch of its own (D81). What the lost attempt
   left behind is never read, because nobody knows how complete it is.

**Why repeating is safe.** Until its last commit, a run changes nothing but its own branch, and outside at most a test
system that is made for it (section 6). That commit holds all its records and its completion together (D81). So a lost
attempt has either done everything or nothing.

| What is lost | What happens |
| --- | --- |
| the agent instance crashes, the provider is alive | the provider reports it at once; nobody has to wait for the sign of life |
| the instance hangs | the provider ends it when the longest allowed time is over |
| the provider or its machine is gone | no sign of life; steps 2 to 5 |
| only the connection to the provider | the same; but the old attempt may go on working, see below |
| the run is completed, but the message got lost | step 3: done, without a second attempt |
| the medium cannot be reached | the run tries again to commit while its provider is alive; no new runs start |
| the dispatcher itself | running attempts go on and commit; after its restart it compares the queue with the medium and goes on |
| a conversation (HUC-03) | the next message opens a new run, which reads the thread; an unanswered message does so at once |
| a direct session (HUC-03) | nothing; it belongs to the person |

**Two attempts at once.** A provider that was only cut off does not know that its attempt counts as lost. It may finish
after the second attempt has started. **The completion that is first in the medium counts,** whichever attempt wrote
it. The other one finds it there and stops. The same rule holds for cancelling (HUC-06): if the cancellation is first,
a later completion does not count.

**When it does not get better:**

- **A limit on attempts.** After three attempts (starting value) the run has failed. Otherwise a request that makes
  every agent crash would run forever. Lost attempts count towards the budget of the change.
- **The change owner gets a notice** with the cause, as far as it is known. The request stays open, and what depends on
  it waits. The owner can try again or replace, take over or withdraw the request (HUC-06).
- **A broken provider gets no more runs.** One that fails at once is free again at once, so it would claim run after
  run and use up all their attempts. After several failures in a row it is set aside, and the platform maintainer gets
  a notice. These failures do not count as attempts of the runs.
- **No provider may or can claim the run.** It is not lost, it waits. After a while the change owner and the platform
  maintainer get a notice.

All values here, such as the interval and the limit, are technical settings of the platform in the control repository.
They are not settings of the customer.

**Open** (implementation): saving intermediate states, so that long runs do not start from the beginning.

### SUC-02: Pause at a limit or an escalation point

![Figure 10a: SUC-02, what the dispatcher checks before it queues a run](figures/concept-10a-suc-02-checks.png)

Figure 10a: SUC-02, what the dispatcher checks before it queues a run.

The system pauses by itself in two situations. A **limit** says "this has become too much". An **escalation point**
says "a person must look at this" (D35, D37).

| Cause | What pauses | Who gets what | It goes on when |
| --- | --- | --- | --- |
| the budget does not cover the next run | all new runs of the change, also conversations | owner: notice | the owner raises the budget |
| a run has used up its own budget | its chain | owner: notice | the owner allows more or replaces the request |
| the chain of agent requests is too long | the chain | owner: notice | the owner lets it go on; the count starts again |
| too many rounds between two disciplines | the chain | owner: notice | the owner decides the matter or redirects it |
| a finding of high severity | the chain | holder of the discipline: blocking question | it is answered |
| a finding relevant to security | the chain | holder of sec: blocking question (section 6) | it is answered |
| a change of scope | the chain | owner: proposal | it is confirmed or declined |
| two disciplines contradict each other | the chain | owner: blocking question | it is answered |
| an answer needs a person's judgment | the chain | holder of the discipline: blocking question | it is answered |

Where a discipline has no holder, its stand-in takes the holder's place, also for sec (D35).

![Figure 10b: SUC-02, only the affected chain pauses](figures/concept-10b-suc-02-chain.png)

Figure 10b: SUC-02, only the affected chain pauses.

**How it works:**

1. The dispatcher checks before every run, never in the middle of one. Running runs finish, and their results wait.
2. If something is not clear, the run is recorded as waiting. The person gets one notice or question per pause, however
   many runs wait.
3. When the cause is settled, the dispatcher checks again and goes on by itself. Nobody has to resume.
4. If nobody reacts, the rules of HUC-04 apply: a reminder, then the stand-in or deputy. The work never goes on
   silently.

**A budget that cannot be overspent.** Every run has a budget of its own. The dispatcher sets this amount aside before
the run starts, and what is not used goes back. So it notices before a run, not after it, that the money is not enough.
At 80 percent (default, D102) the owner gets an early notice, so that the pause does not come as a surprise.

**A run that has used up its own budget** ends in an orderly way: it commits its draft and says that it is not
finished. It is not lost, so it is not repeated as in SUC-01. A second attempt would fail at the same limit.

**What counts as a chain.** A request and everything that comes from it. Only requests written by agents count for its
length; when a person confirms, answers or requests something in it, the count starts again. The limit is there to
bring in a person after a while, not to forbid long work.

**Several causes at once.** All must be settled. Raising the budget does not answer an open question, and neither ends
a pause by a person (HUC-06).

**Who recognizes an escalation point?** The dispatcher, from structured fields such as the severity, never from text.
An agent can raise an escalation, but it can never lower or suppress one (D59), and it cannot change a budget or a
limit (D56).

| The same for everyone | Setting of the customer |
| --- | --- |
| the checks and their order; what pauses; that it never goes on silently | the amounts: budget, chain length, rounds |
| the escalation points in the table (baseline) | additional escalation points; none can be removed |

Defaults: ten agent requests in a chain, three rounds between two disciplines (D102). They are not based on evidence;
use will calibrate them (OP5).

### SUC-03: Mark as stale when an input changes

![Figure 11a: SUC-03, an accepted input changes](figures/concept-11a-suc-03-stale.png)

Figure 11a: SUC-03, an accepted input changes.

An accepted artifact is **stale** when one of its inputs has a newer accepted version than the one it was built on. It
stays in place and stays valid as history, but its change cannot close until someone has checked it again (D20).

**What sets it off?** Only a new *accepted* version, never a draft and never an edit in an external tool (D22). It can
come from three places:

- a signature in the same change;
- another change that closed first, when `develop` is merged into this change (D28);
- a source that turned out to be bad and is withdrawn (D72). An input that is removed counts as changed.

**How it works:**

1. Every artifact records its inputs with their exact versions. After each acceptance the dispatcher compares them with
   the versions that are valid now. This is a comparison of versions, not a judgment.
2. What was built on the older version is stale. The discipline gets a notice with the difference between the two
   versions, and the dispatcher queues a run for it, with the usual checks (SUC-02).
3. The agent checks the artifact against the difference. It either says "still holds", with a reason, or writes a new
   draft. If a person wrote the artifact, the agent only writes findings, and the person changes it (D15).
4. The holder of the discipline signs, in both cases, as in HUC-05. "Still holds" is a signature too: it says that the
   same version is valid with the new input.

**Stale is calculated, not stored.** Nobody sets or removes a mark. It follows from the versions in the medium, so it
cannot be forgotten, and after a crash the dispatcher finds the same result again. The notice is only the message about
it.

![Figure 11b: SUC-03, one step at a time](figures/concept-11b-suc-03-steps.png)

Figure 11b: SUC-03, one step at a time.

**One step at a time.** Only what used the changed input directly becomes stale. If the design still holds, its version
does not change, and the code built on it is not touched. If the design gets a new accepted version, the code is next.
So a small correction does not set off checks everywhere.

**As precise as the input.** If an artifact names a single item as its input, such as REQ-07, only a change of that
item makes it stale. If it names the whole document, every change does.

**What about work that is not accepted yet?**

| State when the input changes | What happens |
| --- | --- |
| run is waiting | nothing special: it reads the new version when it starts |
| run is working | it finishes (SUC-02); its draft is then handled like the next row |
| draft waits for review | it cannot be signed as it is (D17); the agent checks it first, so that nobody reviews outdated work |
| a person is reviewing it | the review view says so at once; the versions are compared again at the moment of signing |

**May new work build on something stale?** Yes, as on a draft: work may start from it, but its result cannot be
accepted before the input is (D17). A request can demand accepted inputs; then the run waits. The dispatcher checks
only what the request demands.

**Several inputs change in a short time.** There is one open check per artifact. A further change joins it, as long as
its run has not started.

**The change that alters an input carries the consequences.** Artifacts from earlier changes can become stale too, for
example code that has long been on `develop`. They are checked in the change that altered the input, not later. If this
makes the change larger than agreed, that is a change of scope, and the owner decides (SUC-02). They can go on, or take
the altered input back. They cannot close with stale artifacts, because `develop` would then contradict itself.

**Where it ends.** When no new version comes out of a check, nothing further becomes stale. If two artifacts keep
changing each other, the limit on rounds brings in the owner (SUC-02).

**What the system cannot see:**

- An input that was used but not recorded. The review by the AI counterpart looks for this and reports it as a finding.
- `inherited` content (HUC-01) has no recorded inputs, so it never becomes stale. The review view shows "inputs
  unknown", not "up to date".

| The same for everyone | Setting of the customer |
| --- | --- |
| the comparison; one step at a time; the close gate | whether one person may confirm several "still holds" in one go (default: yes, each with its own record, D106) |
| a person signs "still holds" too | a second signature for some disciplines |

### SUC-04: Warn of overlaps between changes

![Figure 12a: SUC-04, three kinds of overlap](figures/concept-12a-suc-04-kinds.png)

Figure 12a: SUC-04, three kinds of overlap.

Two open changes overlap when the work of one affects the work of the other. Neither sees the other's branch, so
without a warning this is noticed only when the second one wants to close (D28).

| Kind | Example | Recognized by |
| --- | --- | --- |
| **Same item:** both alter it | both alter REQ-07 | the dispatcher, from what each change alters |
| **Input:** one alters what the other builds on | CH-042 alters REQ-07; a design in CH-043 is built on it | the dispatcher, from the recorded inputs (SUC-03) |
| **Same topic:** nothing in common that can be compared | shorter sessions in one, "stay signed in" in the other | the coordinator, an agent, by judgment |

The first two are facts. A comparison of file names alone would miss the second kind, and this is common: in one
benchmark, 47% of merge conflicts happened between changes that listed no common file. The third is an estimate. The
coordinator looks for it when a change opens (HUC-02) and when its scope changes, and reports it as a *possible*
overlap, with a reason.

**How it works:**

1. The dispatcher compares the open changes whenever a draft is completed or accepted, and as soon as a request names
   what it will alter. So the warning comes before anyone signs, not after.
2. The owners of both changes get one notice: what overlaps, in which versions, and who works on it. There is one
   notice for each pair of changes. It is updated, not repeated.
3. **Nothing stops.** An overlap is not an error, and many settle themselves. The work in both changes goes on.
4. The owners decide what to do. Each can ask the coordinator for a proposal.

**What the owners can do:**

| Decision | What happens technically |
| --- | --- |
| **Go on** | nothing; the first to close wins, and the other adapts (figure 12b) |
| **Set an order** | recorded as "CH-043 closes after CH-042"; the close gate of CH-043 checks it |
| **Move a part** | the request is withdrawn in one change and made in the other (HUC-06) |
| **Join the changes** | one is abandoned; the other starts from its archive and reviews its drafts again (HUC-06) |

Going on needs nobody's consent. The other three need both owners. If they do not agree, the role that covers the
coordinator across changes decides (D77).

An order cannot form a circle; the system refuses the entry that would close it. If the first change is abandoned, the
order ends, and the owner of the second gets a notice.

![Figure 12b: SUC-04, the first change closes](figures/concept-12b-suc-04-first-closes.png)

Figure 12b: SUC-04, the first change closes and the second adapts.

**When the first change closes:**

1. `develop` has moved. If something changed there that CH-043 alters or builds on, the tooling merges `develop` into
   `change/CH-043` at once. If not, this happens at the latest before CH-043 closes.
2. **Without a conflict,** no new review is needed for the merge itself (D27). What was built on an older version is
   now stale and is checked again (SUC-03).
3. **With a conflict,** an agent of the discipline drafts the merged version, and the holder of the discipline signs
   it. The tooling never chooses a side.
4. In both cases the automatic checks of the project, such as its tests, run again. A merge without a conflict only
   shows that the texts fit together, not that the result works. A failed check is a finding.

Adapting at once costs some checks along the way, but nobody works for days on something that is no longer true.

**Both want to close at the same time.** Only one close at a time reaches `develop`. The second compares again, finds
that `develop` has moved, and goes through the steps above first.

**What the system cannot see:**

- Work that is not in the medium yet: a run in progress, a direct session or an edit on someone's computer. It becomes
  visible with the first completed draft.
- A commit that reaches `develop` without a change. It is handled like a change that has closed, but nobody could be
  warned.
- A topic that the coordinator does not recognize. The checks after the merge are the last safety net.

With several repositories, all of this works across them, because every version names its repository (D84).

| The same for everyone | Setting of the customer |
| --- | --- |
| the comparison; one notice per pair; the first to close wins | who decides across changes (default: pm, D105) |
| merge, stale and checks after a close | which automatic checks the project has |

### SUC-05: Hand out a run

When a request may start (SUC-02), the dispatcher queues a run. An agent provider that the provider map allows claims
it and starts a new agent for it (D78, D79). How this works in detail: [implementation
notes](../implementation/implementation-notes.md), sections 3 to 6.

## 6. Who may see what

How is content kept from someone who should not see it? One rule covers security findings, public channels, AI services
and external systems (D92 to D96).

![Figure 17a: who may see what](figures/concept-17a-who-may-see-what.png)

Figure 17a: who may see what.

**Every place has an audience.** The place decides, not a mark on a document, so nobody can forget the mark:

| Audience | Who may see it | For example |
| --- | --- | --- |
| **public** | anyone | a public repository, public tickets |
| **team** | the team | a private repository, the team chat |
| **restricted** | persons named in the settings | the restricted repository, a direct message to the holder of sec |

**The rule: a run reads only what everyone who sees its results may see.**

- Each run has one audience, taken from the place of its request and fixed before it starts. The dispatcher checks it
  as a field, never from text.
- It reads from places with the same or a wider audience. It writes to places with the same or a narrower one.
- Only a person can give content a wider audience. This is a record of its own, for one exact version.

So nobody has to filter what an agent says: what it has not read, it cannot give away. The rule is an old one from
access control: no reading up, no writing down.

**Audience is not trust.** The trust level (concept section 2.15) says where content comes from and what it may cause.
The audience says who may see it. An outsider's report can be both external and restricted.

### A weakness in a public repository

![Figure 17b: a weakness in a public repository](figures/concept-17b-weakness-in-public.png)

Figure 17b: a weakness in a public repository.

**The restricted repository.** A project with a public repository also has a private one, with a copy of the product
branches and records branches of its own. The setup checks this when it connects the project (HUC-01, step 2) and does
not connect a public project without it. Records alone are not enough: a fix on a public branch shows the weakness as
clearly as a report.

1. **Find.** An agent marks a finding as relevant to security. The tooling then puts it into the restricted repository;
   the agent does not choose. The public record gets only an entry "content withheld", and the run ends.
2. **Judge.** The holder of sec, or the stand-in where there is no holder, gets a blocking question. The answer is the
   disposition of the finding. The message in the channel says only that something waits. There are three answers:

   | Answer | What happens |
   | --- | --- |
   | it is only in this draft, not on `develop` | the finding is published and handled like any other |
   | it is no weakness | the finding is closed with a reason and stays restricted |
   | it is already on `develop` | a restricted change is opened to fix it |

   In all three cases the public change goes on. Unless the finding is published, its next run learns only that it may.
3. **Fix.** A restricted change works like any other (HUC-05, HUC-07), but all its branches and records are in the
   restricted repository. So whoever signs in it must be allowed to see that repository. Changes on the public
   `develop` are merged into it as usual (SUC-04).
4. **Close.** The fix reaches the public `develop` in one merge. From then on it shows the weakness, so the owner
   closes only when the release is ready.
5. **Publish.** A person writes a description for the public. The restricted records stay where they are. When and how
   a weakness is published is a process of the customer.

**Details:**

- **"Content withheld" says nothing about the reason.** It is also used for personal data or a customer's secret. That
  something was withheld can be seen; this is accepted, because otherwise the public records would have gaps.
- **The order of writing.** The one-commit rule cannot span two repositories. The restricted record is written first,
  then the public commit with the completion. If the run is lost in between, the holder of sec still gets the finding.
- **If the restricted repository cannot be reached,** the run waits as in SUC-01. It never writes to the public one
  instead.
- **Overlaps** (SUC-04) between a restricted and a public change are reported only to the owner of the restricted one.
- **A report from outside.** Someone who describes a weakness in a public ticket has already published it. The gateway
  answers with the record id only, and the work on it is restricted. A private report on the git host is a channel of
  its own, with the audience restricted.
- **Published by mistake** means published. Deleting does not help, because copies exist. The holder of sec is told at
  once, and a secret is replaced.

**Not taken:**

- *Only a short notice, without content.* Then the finding is lost when the run ends.
- *Encrypted records in the public repository.* The fix would still be visible, and a lost key opens everything later.
- *The private work area of the git host.* On GitHub, automatic checks and other integrations have no access to a
  [temporary private
  fork](https://docs.github.com/en/code-security/tutorials/fix-reported-vulnerabilities/collaborate-in-a-fork), so
  Aidrid could not work there. GitLab itself uses a [private
  fork](https://docs.gitlab.com/user/project/merge_requests/confidential/) for this, much like the restricted
  repository.

**What it costs:** a second repository, and the automatic checks of the project must run there too.

### A channel that outsiders can read

The settings name the audience of each channel. If it is missing, the channel counts as public; so does a team channel
with guests.

| In a public channel | |
| --- | --- |
| The agent reads | only public content; for a private project this is nothing, unless the customer names something |
| It replies | only to team members (HUC-03), and says that it is an AI agent |
| A reply is posted | after the person who asked has released it (see below) |
| Questions, reminders, digests | never there; the ticket says only "waits for the team" |
| `status` and `help` | answered privately; where the tool cannot do that, with a link |
| Record ids and the result of a change | yes |

**How a reply is released.** The agent's reply does not go to the public channel but first, as a draft, to the person
who asked.

1. The person asks in the public channel, for example in a ticket.
2. The gateway shows the draft where only this person sees it: as a direct message in the team chat, or in the inbox.
3. Below the draft are two buttons: **Post** (`confirm`) and **Discard** (`decline`). The person can edit the text
   first.
4. After **Post**, the gateway posts exactly this text in the public channel, with a note that an AI agent wrote it and
   who released it. Without a click nothing is posted.

A ticket has no buttons and no private messages, so the release never happens there. This is not a new command.

**Why a person releases each reply:** what is said to outsiders counts as the word of the team, for example a date or a
promise. The customer can give this permission in advance for a channel. It does not count when an outsider has written
in the thread, because the run then reads external content (D56).

For a longer exchange the person changes to a team channel or a direct session, and only the result goes to the public
one.

### Models and tools

A model that another company runs also gets to see content. So each service has an audience too, listed in `.aidrid/`:

| Content | May go to |
| --- | --- |
| public | any service |
| team | services that the settings name for it |
| restricted | services that the settings name for it explicitly |

- **For runs** this is enforced: the dispatcher gives a run only to a provider whose service may see its audience. For
  a tainted run, the call to this service is an exception from "no egress" (D56).
- **For direct sessions** it is a rule for people, not a lock. The start command refuses a service that is not listed,
  and the commit names the tool. But whoever may read a repository can also open it with another tool. Only the access
  rights of the repository really protect it.

### External systems during a run

The system under development may talk to others, for example a partner's test system, and an agent may have to try that
out. An external system does two things at once: it learns something, so it has an audience, and its answer comes from
outside, so it is external content (concept section 2.15).

![Figure 17c: external systems during a run](figures/concept-17c-external-systems.png)

Figure 17c: external systems during a run.

**The normal case is no access.** The simplest way comes first:

| Need | Way | Access during the run |
| --- | --- | --- |
| know how a system answers | a recorded answer in the repository, reviewed like any artifact | none |
| use a known library | the version and checksum are fixed in an accepted file | only to fetch exactly this file |
| try something out in a test system | the system is on the list, and the request names it | yes, through the outbound proxy |
| search the open web | a run of its own with the audience *public* | yes, but it has read nothing that is not public |
| cause something real: deploy, send, pay, order | a proposal that a person confirms; code carries it out | none |

Recorded answers are better for most work, not only safer: every attempt gets the same input (SUC-01), and it costs the
partner nothing. A new library is not known yet, so adding one is a draft with external content (D70).

**The list of external systems** is in `.aidrid/`. It is read from `develop` only, so no change can extend its own
access. An entry says:

- which system, and what it is needed for;
- the audience: which content it may get at most, as for AI services;
- reading only, or also writing. Writing is only for test systems, where a repetition does no harm;
- a reference to the credentials, never the credentials themselves;
- if wanted, the disciplines that may use it, and a limit on the number of calls.

An entry needs two signatures, as all governance settings do (D39); for a new one, the holder of sec is one of the
two, or the stand-in where there is no holder. This is also the go-ahead for writing to a test system (D56). After
that no run needs a separate permission.

**How it works:**

1. The request names the systems that it needs. This is a field, so the dispatcher can compare it with the list. If a
   system is missing there, the run does not start, and the change owner gets a notice.
2. The run counts as **tainted from the start**, not only from the first answer. So its limits do not change while it
   works, and nobody has to notice the moment.
3. The agent has no direct way out. All calls go through the **outbound proxy**, which is code of the provider. It lets
   only the named systems through and adds the credentials. The agent never sees them.
4. The run keeps a copy of the answers that it relied on, next to the draft. So the reviewer sees them, and later runs
   need no access.
5. The completion names the systems that were used. The proxy counts the calls and logs them, without their content.

**Why this is strict.** An agent becomes dangerous when three things come together: it can read what is confidential,
it reads external content, and it can send something out. This is known as the [lethal
trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/). Here the second is always given, so the other
two are limited: the run reads only its declared inputs, only what the system may see, and reaches only that one
system. A proxy that holds the credentials is [common
practice](https://code.claude.com/docs/en/agent-sdk/secure-deployment) for agents.

**No real effect during a run.** A run can be repeated or cancelled at any time. An e-mail or a payment cannot be taken
back and would perhaps happen twice. So the agent only proposes it, a person confirms it, and code carries it out
afterwards. If it is not clear whether it worked, the code does not try again but asks the person.

**When the system does not answer:**

- If the work is possible without it, the agent goes on and states what it did not check.
- If not, the run ends as `waits`. The dispatcher tries again after an hour, three times at most (starting values).
  Then the change owner gets a notice.

**The open web** has no list of addresses, because a search leads anywhere, and the address of a page can carry
information out. So such a run may read nothing that is not public, including its own request. In a private project a
person therefore releases the wording of the request first. The result is a draft with sources, and other runs read it
as external content.

**Not taken:**

- *Tainted only from the first answer.* The run would have read freely before and could then carry it out.
- *Allow access for a whole discipline.* Then every run of it would be tainted, also those that need no access.

### What remains

- An external system on the list can pass on what it gets. The list limits what this can be, not what happens then.
- An agent that does not recognize a weakness, or hints at one in a public draft. The scan between runs and the
  reviewer may notice it, but this is not certain.
- A person who writes something restricted in a public place.

| The same for everyone | Setting of the customer |
| --- | --- |
| the three audiences and the rule; only a person widens an audience | who belongs to *restricted*; the audience of each channel and service |
| security findings go to the restricted repository | when and how a weakness is published |
| replies in a public channel need a release | a permission in advance for a channel |
| access only through the proxy; no real effect during a run | which external systems are on the list, and their limits |
