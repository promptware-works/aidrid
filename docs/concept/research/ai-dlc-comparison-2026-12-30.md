# Aidrid and AI-DLC compared

- Date: 2026-12-30. It adds to the AI-DLC part of the [survey](sota-2026-12-28.md) and does not decide anything.
- Aidrid: [concept 2.1](../vision.md) with the [decision records](../../decisions/README.md), as amended on 2026-12-30.
- AI-DLC: [AWS Labs, AI-DLC workflows](https://github.com/awslabs/aidlc-workflows), version 2.12.0 at commit
  [`2c59c16`][aidlc]. All links to it point to this commit.
- Marks: **[J]** = judgment, not a sourced fact. "Not found" = not found in the guides and references that were
  searched.

## Summary

AI-DLC is stronger today, because it exists and works. Aidrid is stronger in its design for teams where it matters who
accepted what. Aidrid has no code yet, so its advantages are a design, not a result.

The two also have different subjects. AI-DLC guides a piece of work through stages. Aidrid organizes the
responsibility between people and agents.

## Where Aidrid is stronger, as a design

| Topic | Aidrid | AI-DLC |
| --- | --- | --- |
| Who may accept | a coverage map names a holder and a stand-in per discipline (D16) | a question names a role, but [anyone can answer it][modes]; a [sign-off by the lead][signoff] is optional and off by default |
| Human acceptance | a person signs every acceptance (D13) | every stage ends with a gate, but while building, ["Continue automatically"][gates] waives the ordinary checkpoints |
| An input changes | what was accepted on top of it becomes stale and blocks closing ([DDR-004](../../decisions/DDR-004-versions-inputs-and-stale.md)) | the status lists affected stages, but [by default in most plans][edited] no stage is raised as behind, and a warning is advice, not a stop |
| Injected instructions | a run that read untrusted content has narrowed capabilities (D56) | documents are [marked as data, not instructions][untrusted]; narrowing what the agent may do was not found |
| Where people work | tickets, chat, IDE and web view, with rules on who may see what ([DDR-010](../../decisions/DDR-010-channels-surfaces-and-conversations.md), [DDR-013](../../decisions/DDR-013-audiences-who-may-see-what.md)) | in the coding assistant; a chat or ticket channel was not found |
| Cost | a budget per change, reserved before each run (D37) | a spending limit was not found |

## Where AI-DLC is stronger

- **It runs.** It has an installer, works in [seven coding assistants][readme] and has a large test suite.
- **It says how to do the work.** It brings 33 stages, 14 agents and 11 workflow profiles. Aidrid says who decides, but
  hardly how to write good requirements or a good design.
- **It is easy to start.** One person begins with one command. Aidrid needs a dispatcher, a gateway and a coverage map
  first.
- **It traces code to its review.** It can check whether a commit [matches what was reviewed][provenance], also after a
  squash. It states how far each result can be trusted.
- **Several teams can build at once.** A team [claims a part of the work][teams] and builds it in its own workspace.
- **It has users.** The repository had about 7,600 stars and daily commits on this day. Aidrid's default values are not
  based on evidence yet (OP5).

## What the survey did not mention

The survey of 2026-12-28 read only parts of the AI-DLC docs. It is still right that anyone may answer a question, and
that there is no coverage map and no stand-in rule. It does not mention three things:

1. **Work by several teams,** with claims and an optional sign-off by the lead.
2. **A check that a person is present.** An approval is refused without a recorded message from a person. The docs state
   the limit: this proves [presence and order, not authorship][presence]. No assistant gives a hook an identity that a
   process of the same user cannot copy.
3. **Tracing of commits** to the review of their content.

## What follows for Aidrid [J]

1. **D108 is the hardest promise.** A signature counts only with a confirmation that no agent can give. The limit that
   AI-DLC describes applies to Aidrid too, so the confirmation has to happen outside the reach of the agent, for example
   in the web view or on the git host (OP11).
2. **Do not compete on stages and agents.** The difference lies in responsibility, acceptance and staleness.
3. **Test the difference early, in one small slice:** one change, two disciplines, a signature, and staleness when an
   input changes.

## Not verified

- The [specification PDF][spec] of AI-DLC was not read, and AI-DLC was not run.
- The documentation was searched by topic and read in part, not from start to end.
- The number of stars comes from the GitHub API.

[aidlc]: https://github.com/awslabs/aidlc-workflows/tree/2c59c166b02c4e2587f698d652ca8254c7aededa
[readme]: https://github.com/awslabs/aidlc-workflows/blob/2c59c166b02c4e2587f698d652ca8254c7aededa/README.md
[modes]: https://github.com/awslabs/aidlc-workflows/blob/2c59c166b02c4e2587f698d652ca8254c7aededa/docs/guide/07-interaction-modes.md
[presence]: https://github.com/awslabs/aidlc-workflows/blob/2c59c166b02c4e2587f698d652ca8254c7aededa/docs/guide/07-interaction-modes.md
[edited]: https://github.com/awslabs/aidlc-workflows/blob/2c59c166b02c4e2587f698d652ca8254c7aededa/docs/guide/07-interaction-modes.md#after-a-stage-is-finished
[gates]: https://github.com/awslabs/aidlc-workflows/blob/2c59c166b02c4e2587f698d652ca8254c7aededa/docs/guide/04-phases-and-stages.md
[untrusted]: https://github.com/awslabs/aidlc-workflows/blob/2c59c166b02c4e2587f698d652ca8254c7aededa/docs/guide/02-your-first-workflow.md
[teams]: https://github.com/awslabs/aidlc-workflows/blob/2c59c166b02c4e2587f698d652ca8254c7aededa/docs/guide/workshop-mode.md
[signoff]: https://github.com/awslabs/aidlc-workflows/blob/2c59c166b02c4e2587f698d652ca8254c7aededa/docs/guide/workshop-mode.md#a-second-person-on-solo-work-and-the-leads-sign-off
[provenance]: https://github.com/awslabs/aidlc-workflows/blob/2c59c166b02c4e2587f698d652ca8254c7aededa/docs/reference/20-commit-provenance.md
[spec]: https://github.com/awslabs/aidlc-workflows/blob/2c59c166b02c4e2587f698d652ca8254c7aededa/assets/AI-DLC-Workflows-2.0-Specification.pdf
