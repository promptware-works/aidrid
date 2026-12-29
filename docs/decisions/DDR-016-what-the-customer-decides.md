---
title: What the customer decides
status: Accepted
created: 2026-12-29
accepted: 2026-12-29
supersedes:
superseded_by:
---

# DDR-016: What the customer decides

Covers D39, D98 and D100 to D107. D39 and D98 come from [concept 2.1](../concept/vision.md), the others are new.

## Problem

Teams differ in how they work, so Aidrid has settings. Until now they were spread over twelve records, and the starting
values stood only in the explaining documents, where a decision cannot be told from an example. A customer could not
see in one place what they may change, how far, and who has to agree. It must also be clear what no customer can change.

## Decision

Aidrid brings a default for its business rules and values, and the customer may change it in `.aidrid/` within a
limit. The limits are fixed. So is the **baseline**, which can only be tightened. The settings change like everything
else, through a change, and the ones that decide who may do or see what need two signatures.

| # | Decision |
| --- | --- |
| D39 | The project configuration in `.aidrid/` changes only through a change. Its governance parts (coverage map, review rules, minimum autonomy modes, escalation points, lists of channels, AI services, external systems and security-relevant content) need two human signatures, one in a solo team: one from a person who may merge into the collecting branch, the other from any other person in the coverage map. The other settings need one, from a person who may merge into the collecting branch. Loosening notifies every human; the first version is approved by whoever may merge into the collecting branch |
| D98 | A project is connected by a change request that adds `.aidrid/`, approved by whoever may merge into the collecting branch; existing content is scanned and marked `inherited`: valid as an input, trust level internal, never reviewed; what the scan blocks is quarantined |
| D100 | The baseline of the business processes: review and signing (D7, D13 to D15, D18, D46, D108), the two signatures for governance settings (D39), the baseline escalation points (D35), the rules on security (D70, D93), one owner per change (D32), the close gate (D26), and that silence is never an answer (D88). The customer may tighten these rules, never loosen them |
| D101 | Default waiting times for a blocking question: a reminder after one working day, the stand-in after two, the change owner after three |
| D102 | Default limits: ten agent requests in a chain, three rounds between two disciplines, a notice to the owner at 80 percent of the budget |
| D103 | Default: a run proposes at most three new changes |
| D104 | Default: a conversation ends 30 minutes after its last message |
| D105 | Default: the role pm steps in for an absent owner without a deputy, and covers the coordinator across changes |
| D106 | Default: one person may confirm several "still holds" in one go, each with its own record |
| D107 | Settings that say who may open, close or pause a change, who steps in for an owner or across changes, who belongs to *restricted*, and which channel identity belongs to which team member, count as governance parts (D39), because they decide who may act or see |

### What the customer may set

*Signatures* is the number that D39 and D107 ask for; in a solo team it is always one. The review settings count as
"review rules" in D39.

| Setting | Default | Limit | Signatures | From |
| --- | --- | --- | --- | --- |
| **Roles and disciplines** | | | | |
| holder and stand-in of each discipline | none, the customer names them | at most one of each; without either, the discipline accepts nothing | two | D16 |
| disciplines in use | the seven and the coordinator | each needs an AI counterpart and an entry in the coverage map; sec and the coordinator always stay | two | D40 |
| who steps in for an owner without a deputy | pm | a person | two | D89, D105 |
| who decides across changes | pm | a person | two | D77, D105 |
| **Review** | | | | |
| stricter review, such as two persons | the baseline | only stricter | two | D19, D20 |
| isolated review of a draft that the signer asked for | on | the signer still reviews; D70 always holds | two | D91 |
| another model for isolated reviews | not required | none | two | D38 |
| several "still holds" in one go | yes | each has its own record | two | D20, D106 |
| signed commits | not required | only stricter | two | D24, D66 |
| **Owning and steering a change** | | | | |
| who may open a change | any human role | a person; agents only propose | two | D12 |
| who closes it | the owner | a person, and only after the close gate; if the named role is absent, its stand-in | two | D26 |
| who may pause it | any team member | the owner always can; only the owner, or whoever steps in, resumes | two | D89 |
| minimum autonomy mode per discipline | none, so `auto` is possible | only stricter | two | D34 |
| additional escalation points | none | those of the baseline stay | two | D35 |
| default budget of a change; its owner sets the actual one | no value yet (concept OP5) | reserved before each run | one | D37 |
| team budget for conversations without a change | no value yet (concept OP5) | reserved before each run | one | D37, D85 |
| chain, rounds, early notice | ten, three, 80 percent | chain and rounds always have a limit | one | D37, D102 |
| waiting times | one, two, three working days | silence is never an answer | one | D88, D101 |
| proposals for new changes per run | three | always a limit | one | D90, D103 |
| automatic checks of the project | those that the project has | they run again after every merge of the collecting branch | one | D99 |
| **Attention and conversations** | | | | |
| order of the inbox | as in D44 | nothing that waits for the person is hidden | one | D44 |
| what is pushed | as in D49 | blocking escalations always are | one | D49 |
| who gets the digest with proposals | the holder of the discipline | none | one | D49, D90 |
| end of a conversation | 30 minutes without a message | it also ends when its budget is used up | one | D85, D104 |
| **Who may see what** | | | | |
| channels and their audience | a channel without an audience counts as public | only a person widens an audience | two | D76, D92 |
| which channel identity belongs to which team member | none, the customer names them | the link is authenticated, never a display name | two | D107 |
| replies in a public channel without a release | not permitted | never when an outsider has written in the thread | two | D94 |
| persons in *restricted* | none, the customer names them | whoever signs in a restricted change must be one of them | two | D92, D93, D107 |
| AI services and their audience | none for team or restricted content | the dispatcher enforces it for runs | two | D95 |
| external systems | none | the holder of sec signs, or the stand-in where there is no holder; no effect that cannot be undone | two | D96 |
| list of security-relevant content | no value yet | nobody can remove a mark that the list set | two | D70 |
| **Repositories** | | | | |
| a separate repository for records | no | records never reach the product | one | D83 |

Two things are up to the customer but are not settings: how the coordinator works, which its skills decide (D77), and
when and how a weakness is published (D93). The values of the platform, such as the limit of three attempts (D81), are
not the customer's; they are in the control repository.

## Options turned down

- **Everything can be changed, also the signature.** A signature turns external content into content that other agents
  trust (D55). Without it, *accepted* would mean nothing, and injected text could reach the product unchecked.
- **Fixed rules for opening, closing, pausing, the inbox and what is pushed,** as until 2026-12-29. Customers differ in
  this. None of these rules protects acceptance, as long as a person acts and the close gate holds.
- **Splitting each decision into a fixed part and a part for the customer.** About 27 accepted decisions would change,
  and other documents refer to their numbers.
- **A series of records of its own for business processes.** Aidrid brings no ready process of a customer that would
  fill it.
- **Two signatures for every setting in `.aidrid/`.** The governance parts keep the two signatures that concept 2.0
  already asked for. The others, such as budgets and waiting times, need one: they change often and do not decide who
  signs.
- **Existing content counts as external.** Every run on an existing code base would be tainted.

## Cost

- One more place to look: a rule is in its own record, its default and its limit are here. Both have to be kept in step.
- Two projects that use Aidrid can behave differently. Whoever moves between them has to look at the settings.
- The defaults are not based on evidence; use will calibrate them (concept OP5).
- If a customer lets fewer people pause a change, a problem that someone else notices goes on until one of them reacts.
- A new setting takes effect only when its change closes.
- When a project is connected, no coverage map exists yet. So the first version of all settings, including who signs
  for what, has only the approval of whoever may merge.
- Content marked `inherited` counts as valid and internal although nobody has reviewed it. A scan can miss injected
  text in new wording (concept section 2.18).

## Related

- [Concept](../concept/vision.md), sections 1, 2.5, 2.11 and 2.12
- [How it works](../concept/how-it-works.md): section 1 and HUC-01
- [Design principles](../concept/design-principles.md) 11
- [DDR-007](DDR-007-dispatcher-providers-and-configuration.md): where the settings are stored (D79)
- [DDR-009](DDR-009-disciplines-coordinator-and-business-processes.md): what a business process is (D97)
- [DDR-013](DDR-013-audiences-who-may-see-what.md): a public project can be connected only with a restricted
  repository

## Amendments

- **2026-12-30, D100:** the baseline also holds D108, the confirmation of a signature that no agent can give (DDR-003).
  Decided by the maintainer.
- **2026-12-30, D39:** says who gives the single signature: a person who may merge into the collecting branch.
  Decided by the maintainer.
- **2026-12-30, D107:** the link between a channel identity and a team member needs two signatures. With one, somebody
  could link their own account to a colleague and answer or confirm in their name. Decided by the maintainer.
- **2026-12-30, table:** sec and the coordinator cannot be taken out of use, because D35, D70, D77 and D93 depend on them.
  The team budget is added. The order of closing is removed, because each change declares its own (D84).
  Decided by the maintainer.
