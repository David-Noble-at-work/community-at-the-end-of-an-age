---
title: Public access to AI weights and independent safety decisions
issue: https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/issues/7
status: active
created: 2026-12-09
updated: 2026-12-11
documents:
  - kind: Related work
    url: https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/issues/5
    text: Public model weights and independent local operation
---

# Public access to AI weights and independent safety decisions

## Issue 7

David Noble owns the argument and reviews the edits. Codex will prepare and verify a working draft of the [congressional letter](../../../democratizing-ai.md), [supporting policy paper](../../../democratizing-ai-policy.md) and [reading guide](../../../README.md). This editorial revision needs no separate design document. Delivery for this assignment ends with an owner-reviewed working draft. Publication is a separate decision.

## Starting point

The secondary worktree starts from the [published revision at 97fa92c](https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/commit/97fa92ceb05d1fdd0b2b751745f83a012e4ef500). Four reading-guide edits landed after the [public model-weights revision (#5)](https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/issues/5). Use the published pillar names throughout — **Common Inheritance**, **Open Weights**, **Binding Accountability**, and **Public Trust Governance**. Preserve the guide’s feedback and co-signing invitation and its distinctions among personal, civic, internal and commercial use.

The letter still uses the older pillar names. Its previously approved paragraph describes taking a copy of a model without qualification. The policy paper makes the same claim about every general-purpose model, then recognizes a safety exception later. Keep David’s argument for the freedom to leave a supplier. Make the exception visible wherever the reader encounters the right, including in the first legislative request and the local-operation example.

## Proposed edits

1. **Founding record.** Give the letter a short historical passage after its opening question about control. Give the policy paper the evidence and the limits of the analogy to a knowledge commons. OpenAI encouraged researchers to publish, said it would share any patents and called for broad distribution. Altman described the AI the nonprofit hoped to build as “freely owned by the world.” Musk told Altman that broad availability could keep control from concentrating in one company or a few hands. These statements explain the ambition. Congress would have to create an enforceable right to qualifying weights. Cite the [December 2015 announcement](https://openai.com/index/introducing-openai/), [Steven Levy’s founding-day interview](https://www.wired.com/2015/12/how-elon-musk-and-y-combinator-plan-to-stop-computers-from-taking-over/) and [Y Combinator’s September 2016 transcript, beginning at 11:32](https://www.ycombinator.com/blog/elon-musk-on-how-to-build-the-future).
2. **Open weights and independent testing.** Preserve free access and the ability to keep, run, inspect, adapt and share a qualifying model, including when a paid service closes. Specify the exceptional case in which an independent regulator may limit release under capability thresholds set by law. Require evidence about what a model can do after safeguards are removed, a reasoned decision, judicial review and periodic reconsideration. Match oversight to risk so an ordinary open-weight project can operate. Explain in the paper why a distributed copy can outlast a recall. Gates asks frontier developers to share evaluations before release and calls for restrictions above a capability threshold. Smith advocates mandatory government evaluations and authority to delay dangerous releases. Cantwell proposes continuing independent tests and audits. Cite each position where it is used. [Gates’s letter](https://www.gatesnotes.com/work/make-ai-work-for-everyone/reader/an-open-letter-to-congress) · [Smith’s December 8 proposal](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/) · [Cantwell’s October framework](https://www.commerce.senate.gov/press/dem/release/cantwell-outlines-comprehensive-governance-framework-for-safe-and-secure-frontier-ai/)
3. **National laboratories and public royalties.** Identify Smith’s suggestion to consider a national-laboratory model for the riskiest frontier work. Explain David’s proposal for secure testing and publicly available computing for universities, communities and smaller developers. A regulator would decide on release. Laboratories would supply facilities and expertise, with independent assessment of work they develop. Define the proposed royalty base around commercial AI revenues. Give readers a concrete account of how an audited commons fund could pay for tests, computing and public models. Keep noncommercial operation free and distinguish the royalty from compensation owed to creators, charges for proprietary laboratory use and taxes on extraordinary gains.
4. **Urgency, accountability and essential services.** Put safety legislation and the economic transition on the same timetable. Attribute Smith’s first-half-of-2027 target to Smith. Explain what delay costs workers and why Congress should examine taxes on extraordinary corporate and personal gains. Ground criticism of executives in documented actions, proposals or governance arrangements. Connect the policy paper’s existing analysis of supplier dependence to continuity of water, electricity and communications. Use the agencies’ finding of access to critical networks and their assessment of possible future disruption. Identify AI amplification as a prospective risk. Ask who can defend and restore a service if its supplier is unavailable. [Joint infrastructure advisory, executive summary, p. 2](https://www.ic3.gov/CSA/2024/240207.pdf#page=2)
5. **Editorial scope.** Keep the letter’s five requests, the three Washington questions and the additional oversight question to Warren, first-person experience, signature and staff invitation. Give Cantwell a concrete release-standards question and Murray a concrete laboratory appropriations question. Keep Schrier’s clinical accountability example. Place the institutional detail, source qualifications and worked examples in the supporting paper. Make the smallest changes needed to the reading guide. Preserve the author’s recent edits, the existing research and procurement examples, and links readers already use.

## Verification and owner review

- [x] Compare each new attribution with the original publication or interview. Check speaker, date, wording and scope. Identify which funding and ownership proposals belong to the author.
- [x] Read the three documents side by side for the four pillar names, the presumption of access, the release exception and commercial royalty obligations. Count the five legislative requests and four individually addressed question blocks.
- [x] Render Markdown with the repository’s validation command. Check local links, existing heading anchors and footnote calls in the rendered documents. Check separately for duplicate or unused definitions and open each new external source.
- [x] Compare the entire working diff with the published starting revision, check whitespace, and present the verified edits to David for review.

## Approval and status

On December 9, 2026, David authorized the follow-up issue, secondary worktree and local plan commit. After receiving revision `5138b2d`, he directed that the published reading guide’s ideas carry through both the letter and the policy paper. He also proposed adding Senator Elizabeth Warren on accountability and governance. He asked that quotations be exact and that the argument avoid speculation about motives. The draft retains the three Washington question blocks and adds a fourth for Warren. It attributes her December 9 remarks separately from her December 3 questioning of Huang.

On December 11, David approved the letter’s new opening and asked for it to be applied. It moves from the OpenAI founding statements to the question of control and all four pillars, then makes the economic case through Oracle’s reported workforce and revenue changes and the example of a day’s work done in an hour. Oracle’s fiscal 2025 and 2026 filings support the figures. The letter retains the five legislative requests and the four lawmakers’ questions.

David clarified the purpose of the four pillars on December 11. The letter now asks Congress to ensure that people share in the wealth AI creates and have the power to use it to improve everyone’s life.

David subsequently requested an uncommitted rewrite for review. The letter states the thesis in its opening paragraph, leads each pillar with the legislative ask, and closes by restating the thesis. The economic case draws on the workday example and Oracle’s annual reports. The draft quotes Warren’s December 9 description of executives as “walking around like gods” and gives “We are not impressed” to David in the following sentence.

On December 11, David requested a commit and pull request. The saved letter asks Congress to give the founding ambition the force of law. It cites Gates on the urgency of retraining and worker support, then makes David’s case for a public royalty on commercial AI revenue.

## Verification results

The draft preserves the four published pillar names and all 23 existing section anchors across the reading guide, congressional letter and policy paper. The letter has five requests and four individually addressed question blocks. At David’s request, Common Inheritance gives the human record’s age as more than 5,500 years, with a citation to archaeological evidence of recordkeeping. The repository check rendered all seven tracked Markdown files and validated their local cross-references. A separate check matched all 49 footnote references in the letter and paper to 44 distinct definitions, with no duplicate or unused definitions. The working diff passed the whitespace check.
