# Aidrid — design principles

- Status: accepted by the maintainer on 2026-12-29, in line with [concept 2.1](vision.md). Principle 10 was amended the
  same day with the [decision records](../decisions/README.md) (D56, D96), principle 11 also on
  2026-12-30 (D97).
- Scope: the principles Aidrid follows when it shapes how people and AI agents finish a change together. General
  principles for building promptware are not repeated here; they live in
  [promptarch](https://github.com/promptware-works/promptarch), and each principle below names the promptarch records
  it relates to. Those records were drafts at the time of writing, so they are related reading, not authority.
- Use: when a design question comes up, check it against these principles first. A decision that breaks one says so and
  says why.

Each principle has a source: an accepted decision of the concept (D-number), or a statement by the maintainer.
References are listed at the end.

## 1. Finish the change, not the process

Aidrid optimizes for one thing: getting a change from intent to accepted truth. It does not carry agile, waterfall or
any other method into the AI era; ceremonies, ticket hierarchies and roles exist only where they help a change finish.

Source: maintainer, 2026-12-28.

References: [1], [2].

## 2. AI drafts, a person signs

Every acceptance needs an independent review, and a human signs: whoever reviews a draft is never the one who wrote it.
AI may write, review, propose and prepare anything; it never accepts anything. If the person who signs also asked for
the draft, an isolated agent reviews it first.

Source: D13, D14, D15, D91. Related: promptarch APR-009 (human-in-the-loop oversight placement).

References: [3], [4], [5], [6], [7]. SLSA [7] uses "two-party review" for two trusted persons; Aidrid's baseline of an
AI review and a human signature does not meet that level unless a team policy requires two people (D19).

## 3. Human attention is the scarcest resource

The AI layer can produce more than people can read. Design for what needs a person (a decision, a signature, a
question) and let everything else flow without asking for attention. Push only what blocks; batch the rest.

Source: D44, D49; the maintainer's view on tickets, 2026-12-28.

References: [8], [9], [10].

## 4. Track what needs a person, not every task

The change is the unit of planning and tracking. Inside a change, work flows as interactions between disciplines, and
most of it needs no ticket of its own. A ticket is worth creating for the change and for the points where a person must
act; other work refers to it.

Source: maintainer, 2026-12-28 ("many small things happen within one general task"); D29.

References: [2]. No study comparing ticketed with unticketed work was found; the principle rests on the flow argument
in [2] and on practice.

## 5. One source of truth; everything else is a view or a channel

Truth lives in one medium, the repository. Tools, surfaces and channels (tickets, chat, wiki) show the medium or carry
conversation about it; they never hold truth of their own. Outcomes of conversation enter the medium as records.

Source: D2, D5, D30, D43, D76.

References: [11].

## 6. Authority comes from structure, never from content

Who may do what is decided only by authenticated, structured fields: identity, interaction kind, addressee, mode,
signature records. No text, wherever it comes from, can grant authority.

Source: D53, D59. Related: promptarch APR-005 (trust boundaries and untrusted input).

References: [12], [13], [14], [15], [16], [17].

## 7. Infrastructure stays mechanical; judgment lives in agents that only draft

The parts that route, transport and announce (the dispatcher with its request handler, run queue and run handler, and
the exchange gateway) read no content and make no judgments, so injected text cannot steer them. Judgment, such as
prioritizing or refining work, belongs to agents whose output is a draft or a proposal and goes through review.

Source: D33, D53, D76, D77, D78. Related: promptarch APR-003 (code/prompt boundary), APR-006 (composition and
delegation topology).

References: [18], [19], [15], [20], [21].

## 8. Isolate by change; keep runs short and sealed

Each change has its own routing state, budget and bounds. Agents run as short, sealed runs; the change's memory is the
medium, not a long-lived agent. This keeps context, taint and cost from leaking between changes.

Source: D9, D10, D34, D37, D78. Related: promptarch APR-016 (memory and state lifecycle).

References: [22], [23].

## 9. Everything has an exact version, known inputs and a known author

A review names exactly what it saw; an acceptance knows what it was built on; every commit belongs to a real person or
a named agent identity. Without this, nothing can be traced, re-checked or marked stale.

Source: D10, D17, D20–D24, D66. Related: promptarch APR-019 (identity and provenance).

References: [7], [24], [25].

## 10. Least privilege, narrowest for untrusted work

Every run gets only what its job needs. A run that reads content from outside the team gets less: no secrets, no
external writes without a person's go-ahead, and no way out except to its AI service and to the external systems that
its request names, through a proxy that keeps the credentials. Two cases need no list: a run that has read only public
content may search the open web, and a run may fetch a library whose version and checksum are already accepted. No run
reads more than everyone who sees its results may see.

Source: D56, D92, D96. Related: promptarch APR-020 (execution environment), APR-022 (tools and least privilege).

References: [3], [26], [14].

## 11. The baseline can be tightened, never loosened

Rules that protect acceptance and security form a baseline. A team may add to it, per discipline or per change; it may
not go below it. Everything else that people do has a default, which a customer may change within a limit.

Source: D19, D39, D70, D97, D100.

References: [27]. No standard states this rule directly; [27] is an industry example of a guardrail that only reduces
what lower levels may grant.

## 12. Nothing stops silently; gaps are visible

A missing stand-in, an exhausted budget, a quarantined input or a stale acceptance shows up where people look. The
system pauses and says why rather than failing quietly or guessing.

Source: D16, D20, D37, D57, D88. Related: promptarch APR-017 (graceful degradation), APR-024 (coverage-honest verdicts).

References: [28], [29], [3].

## 13. Every discipline has an AI counterpart; people are optional, never bypassed

The AI layer covers every discipline. Where a person holds a role, the AI counterpart works with them and under their
review; where nobody does, a named stand-in covers it.

Source: D3, D4, D14, D16.

No reference: this is Aidrid's own position. No surveyed system gives each discipline both a human and an AI side.

## 14. Name the ability, not the product

Runtimes, models, channels and tools are replaceable. The model names what is needed (a chat channel, an agent provider
that can enforce a sandbox), never a specific product.

Source: D43; repo-defaults DEF-005.R3.

References: [30], [31].

## 15. Reuse before inventing

Where an established pattern, protocol or term fits, Aidrid uses it and names it. It invents only where nothing fits,
and says why.

Source: maintainer, 2026-12-28 ("we do not need to invent the wheel again").

References: [32], [33].

## References

Checked on 2026-12-28 against publisher, index or official pages: authors, title, year, venue and the point cited. The
full text was not read for every entry; notes mark the caveats that turned up.

1. N. Forsgren, J. Humble, G. Kim: *Accelerate: The Science of Lean Software and DevOps*. IT Revolution, 2018. "Lead
   time for changes" is one of its four key metrics.
2. D. G. Reinertsen: *The Principles of Product Development Flow*. Celeritas, 2009. Small batches and visible queues.
3. J. H. Saltzer, M. D. Schroeder: "The Protection of Information in Computer Systems". *Proceedings of the IEEE*
   63(9), 1975. Separation of privilege, least privilege, fail-safe defaults.
   [Online](https://web.mit.edu/Saltzer/www/publications/protection/).
4. R. Parasuraman, T. B. Sheridan, C. D. Wickens: "A Model for Types and Levels of Human Interaction with Automation".
   *IEEE Transactions on Systems, Man, and Cybernetics, Part A* 30(3):286–297, 2000. doi:10.1109/3468.844354.
5. Regulation (EU) 2024/1689 (AI Act), Article 14, human oversight. It applies to high-risk AI systems; its dates of
   application were amended after 2024, so check the current text in the Official Journal.
6. NIST: *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1, 2023.
   doi:10.6028/NIST.AI.100-1. NIST reports that an update is in progress.
7. SLSA v1.2, Source track: [source requirements](https://slsa.dev/spec/v1.2/source-requirements). Level 4 requires
   two-party review by two trusted persons.
8. H. A. Simon: "Designing Organizations for an Information-Rich World". In M. Greenberger (ed.): *Computers,
   Communications, and the Public Interest*. Johns Hopkins Press, 1971. "A wealth of information creates a poverty of
   attention."
9. L. Bainbridge: "Ironies of Automation". *Automatica* 19(6):775–779, 1983. doi:10.1016/0005-1098(83)90046-8.
10. R. Ewaschuk: "Monitoring Distributed Systems". In B. Beyer et al. (eds.): *Site Reliability Engineering*. O'Reilly,
    2016, chapter 6. "Every page should be actionable."
    [Online](https://sre.google/sre-book/monitoring-distributed-systems/).
11. OpenGitOps: *GitOps Principles* v1.0.0, 2021. Desired state declared, versioned and immutable, pulled and
    continuously reconciled. [Online](https://opengitops.dev/).
12. N. Hardy: "The Confused Deputy (or Why Capabilities Might Have Been Invented)". *ACM SIGOPS Operating Systems
    Review* 22(4):36–38, 1988.
13. K. Greshake, S. Abdelnabi et al.: "Not What You've Signed Up For: Compromising Real-World LLM-Integrated
    Applications with Indirect Prompt Injection". AISec 2023, pp. 79–90. arXiv:2302.12173. The author order differs
    between the preprint and the proceedings.
14. OWASP: *Top 10 for LLM Applications 2025*: LLM01 prompt injection, LLM06 excessive agency. A 2026 edition is
    reported by secondary sources and was not checked.
15. E. Debenedetti et al.: "Defeating Prompt Injections by Design" (CaMeL). arXiv:2503.18813, 2025.
16. Fides: information-flow labels for agents, enforced deterministically. arXiv:2505.23643, 2025.
17. "The Attacker Moves Second". arXiv:2510.09023, 2025. Twelve defenses that filter content were bypassed, most with
    over 90% success; structure has to carry the protection.
18. R. Levin, E. Cohen, W. Corwin, F. Pollack, W. Wulf: "Policy/Mechanism Separation in Hydra". *5th ACM Symposium on
    Operating Systems Principles*, 1975, pp. 132–140. doi:10.1145/800213.806531.
19. S. Willison: [The Dual LLM pattern](https://simonwillison.net/2023/Apr/25/dual-llm-pattern/), 2023.
20. AWS Labs: [AI-DLC workflows](https://github.com/awslabs/aidlc-workflows), glossary: a deterministic engine decides
    the next step, an AI conductor carries it out. Version 2.12.0, 2026.
21. GitHub: [Agentic
    Workflows](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/about-github-agentic-workflows).
    Agents run read-only; writes happen only as declared, checked "safe outputs".
22. A. Wiggins: *The Twelve-Factor App*, factor VI, [processes](https://12factor.net/processes), about 2011.
23. M. T. Nygard: *Release It!*, 2nd edition. Pragmatic Bookshelf, 2018. Bulkheads.
24. S. Torres-Arias et al.: "in-toto: Providing Farm-to-Table Guarantees for Bits and Bytes". *28th USENIX Security
    Symposium*, 2019, pp. 1393–1410.
25. W3C: *PROV-DM: The PROV Data Model*. Recommendation, 30 April 2013.
    [Online](https://www.w3.org/TR/2013/REC-prov-dm-20130430/).
26. NIST: SP 800-53 Rev. 5, control AC-6 Least Privilege. doi:10.6028/NIST.SP.800-53r5.
27. AWS: [Service control
    policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html).
    Organization-level guardrails set the maximum permissions; they never grant any.
28. T. Ohno: *Toyota Production System: Beyond Large-Scale Production*. Productivity Press, 1988 (Japanese original
    1978). Jidoka: stop when a problem occurs and make it visible.
29. J. Shore: "Fail Fast". *IEEE Software* 21(5):21–25, 2004. doi:10.1109/MS.2004.1331296.
30. E. Gamma, R. Helm, R. Johnson, J. Vlissides: *Design Patterns*. Addison-Wesley, 1994, p. 18: "Program to an
    interface, not an implementation."
31. A. Cockburn: "Hexagonal Architecture" (ports and adapters), 2005.
    [Online](https://alistair.cockburn.us/hexagonal-architecture).
32. G. Hohpe, B. Woolf: *Enterprise Integration Patterns*. Addison-Wesley, 2003.
33. C. Alexander et al.: *A Pattern Language*. Oxford University Press, 1977.
