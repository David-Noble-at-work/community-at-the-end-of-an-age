---
title: Split the congressional letter and policy paper
issue: https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/issues/3
status: active
created: 2026-12-06
updated: 2026-12-06
---

# Split the congressional letter and policy paper

## Issue 3

David Noble owns and reviews the [letter and policy paper split](https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/issues/3). Codex prepares the split and verifies the text. At the start of this work, the [congressional letter](../../../democratizing-ai.md) combined the appeal to Washington’s delegation, two sections of policy analysis, and the sources for both.

## Proposed split

Keep the existing address and salutation, the four opening paragraphs, the five requested outcomes in full, the three individual questions, the closing appeal, and the signature in the letter. Move the paragraph beginning “Senator Cantwell, your October 2026 framework” immediately before her question. Move the paragraph beginning “I have worked in software since 1995” immediately before the invitation to speak with staff.

The [companion paper](../../../democratizing-ai-policy.md) opens with “1. Democratize AI while protecting the public” and continues through the final paragraph of section 2. Retain the order of the analysis, with the two paragraphs specified above placed in the letter. Keep the market-capitalization methodology in the paper. Give each document its own cited notes, keeping the full text of each note and the existing source headings where applicable.

Retain the letter at its existing address. Use the existing title in the paper’s metadata and add a link beside the letter in the [repository index](../../../README.md). The editorial change requires no separate design. Moving complete paragraphs preserves the author’s wording and avoids writing new transitions.

## Implementation and verification

- [x] Split the prose and notes. Compare both documents to the original at the byte level, counting each body paragraph and footnote definition exactly once. Check the two paragraph placements, the order of both documents, and the placement of the methodology.
- [x] Add the index link and verify both destinations. Check that each footnote reference has exactly one definition in the same document and that each definition is cited.
- [x] Shorten the index to three entries. Link the two works ready for review and mark the community essay as needing substantial revision. Verify the rendered review labels, links, and painting.
- [x] Revise the opening and article descriptions after owner review. Ground the opening in the author’s argument about knowledge as a common inheritance, and state the independent case for structural limits on corporate power over markets and government.

## Approval and completion

On 2026-12-06 David directed “go” after reviewing the paragraph placements and the verbatim verification approach in chat. David reviewed the plan at `d9c1ef3` and directed “continue” on 2026-12-06.

Compared with the original at `e498426`, the letter contains 23 original body paragraphs and the policy paper contains 39. A byte-for-byte comparison accounted for all 62 exactly once, as well as the full text of all 19 footnote definitions and the market-capitalization methodology. The five congressional requests and both specified paragraph placements were checked in order. Rendering the Markdown with Pandoc verified all 20 footnote references and their internal links, including the repeated citation in the paper. Both index links resolve. Implementation and verification are complete in the issue worktree. David requested a commit and branch push for his review.

On 2026-12-06 David asked for short introductions that invite congressional staff and general readers into the two review-ready pieces. He asked for a punchy, measured critique grounded in the freedom to govern ourselves. He requested a brief, unlinked entry for the essay while it undergoes substantial revision. Both article links and their review status were verified in the rendered index. The essay entry has no link. The painting and license were preserved.

After reading the pushed index, David asked for an opening and descriptions closer to the articles’ voice. The revision draws directly on his comparison of knowledge to air and oceans, his vision of an inventor with an independently controlled AI, his standard for enforcing the law, and the minute of silence in Lviv.

David clarified that Big Tech’s scale and the dependence of businesses and public agencies on its infrastructure form a second claim. The opening gives the paper’s dated combined valuation, explains how supplier dependence affects competition and enforcement, and calls for structural limits. The paper entry names the evidence and the proposed remedies.

## Current owner review

David requested the four-pillar reading guide and a direct link to the unfinished community essay with a prominent draft warning. The letter now links to the supporting paper after the signature. The guide restores the author's AI-assistance disclosure and presents the original Lviv painting at 380 pixels wide.

The candidate was checked against `e498426` on `main`. All 62 original body paragraphs, all 19 source notes, and the market-capitalization method match byte for byte. All 20 citation references resolve within their documents in rendered Markdown. The essay, image, and license match the originals. The candidate awaits David’s review and separate delivery authorization.
