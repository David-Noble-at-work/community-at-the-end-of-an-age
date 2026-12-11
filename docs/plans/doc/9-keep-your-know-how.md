---
title: "Explain why people should keep the models they train"
issue: https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/issues/9
status: active
created: 2026-12-11
updated: 2026-12-11
documents:
  - kind: Related work
    url: https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/pull/8
    text: "Four-pillar congressional letter and policy paper (#8)"
---

# Explain why people should keep the models they train

## Issue 9

Add four sentences to the [congressional letter](../../../democratizing-ai.md) explaining what a worker stands to lose when the model they train can be used only on a supplier’s terms. Revise the [supporting policy paper](../../../democratizing-ai-policy.md) to explain who receives the gains from AI and how a person or institution could keep and run a model adapted with its own expertise. David Noble owns the wording and reviews both documents.

## 1. Proposed passage and placement

The published Open Weights paragraph opens with the legislative request and then discusses subscriptions. Insert the following passage immediately after the opening sentence ending “for personal, civic, and internal use.” Place a footnote on the first sentence so readers can distinguish Nadella’s words from Noble’s question.

> Microsoft CEO Satya Nadella wrote that a company should be able to use a model “without giving up the knowledge that makes it unique.” The same should hold for the rest of us.
>
> If I train a model on what I’ve learned in thirty years of writing software, I should be able to keep and run the version I trained. Why should I have to rent my own know-how back?

Nadella published [*The Reverse Information Paradox*](https://snscratchpad.com/posts/reverse-information-paradox/) on July 12, 2026. His last sentence about what makes a company unique supplies the quotation. Noble’s software example extends the argument to individuals. The policy scope comes from the letter’s existing qualification for model release.

## 2. Edit and verification

- [x] Reread the saved Open Weights paragraph immediately before the insertion. If Noble has edited the insertion point, show him the overlap before changing it.
- [x] Insert the passage and its source footnote. Compare the text before and after to verify that removing those additions reproduces the prior letter exactly.
- [x] Check the quoted words and citation date against Nadella’s essay. Render the repository’s Markdown, verify the new footnote resolves once, and check the diff for whitespace errors.
- [x] Prepare the pull request for Noble’s review with the verified letter and this plan.

Removing the four sentences and their footnote reproduced the letter published in [revision 864d42b](https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/blob/864d42bc93f352fda8f37cd73b9e65546021d00e/democratizing-ai.md) byte for byte. The rendered letter links Nadella’s statement to his essay once. The repository check validated all eight Markdown files.

## 3. Policy paper in the same pull request

- [x] Open with the question of who controls the technology and shares in its gains. Align the account of the human record with the evidence cited in the letter.
- [x] Explain why wages alone cannot distribute the gains. Use Oracle’s annual reports to distinguish the observed headcount change from the number of jobs attributable to AI. Connect the evidence to the royalty proposal and the existing discussion of worker support.
- [x] Carry the know-how argument through to the license and the files needed to operate an adapted model. Attribute the enterprise case to Nadella and the proposed public right to Noble. Preserve the independent safety decision and protections for others’ work and private material.
- [x] Check each new citation, the four pillars, existing section anchors, and both documents’ local links and footnotes. Include the paper in the publication script alongside the letter and plan.

The letter renders the software example as a second paragraph. All 55 footnote calls in the letter and paper resolve to their 50 distinct definitions. Both documents retain their earlier section anchors and link to each other.

- [x] Align the policy paper with Noble’s final letter. Royalties on commercial AI sales fund libraries, open research, and public computing. Windfall taxes on extraordinary AI profits support displaced workers and their communities. The paper also specifies independent testing before release, protections for auditors and whistleblowers, and contract terms that let public services keep operating when a supplier leaves.
