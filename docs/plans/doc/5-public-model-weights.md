---
title: Public rights to AI model weights and independent local operation
issue: https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/issues/5
status: active
created: 2026-12-06
updated: 2026-12-06
---

# Public rights to AI model weights and independent local operation

## Issue 5

David Noble owns and reviews this editorial revision. Codex prepares the text and verifies it. The [letter and policy paper split](https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/pull/4) established the published baseline at `860b125`. Readers already have links to the work.

The published letter asked Congress to determine which rights attach to model weights. David specified the rights Congress should establish. Everyone should be able to obtain the weights free of charge, keep a copy, adapt it, run it privately, and share it. A commercial developer should pay the public for the privilege of refining the common inheritance. The [issue](https://github.com/David-Noble-at-work/community-at-the-end-of-an-age/issues/5) records the paragraph David approved in full.

## Proposed edits

- **[Congressional letter](../../../democratizing-ai.md).** Place the approved paragraph before the five requests. Revise the first and third requests so they ask for the public right and the commercial royalty directly. Keep the five requests, the individual questions and the staff invitation. Leave hardware prices to the policy paper.
- **[Supporting policy paper](../../../democratizing-ai-policy.md).** Explain what a person can do without an AI service provider, who would owe the proposed royalty, and how creators’ rights, privacy and independent safety review fit the proposal. Use Amazon Ergo as a worked example. Compare its published weights and license with an independently reported local run. Name the tested configuration and distinguish measured performance from a claim of parity with a hosted assistant.
- **[Reading guide](../../../README.md).** Explain how someone could choose no supplier at all. Keep the existing four headings pending David’s decision on their names. Preserve the links readers already use and the community essay’s draft notice.

## Verification and delivery

- [x] Verify the approved passage verbatim in the letter and check that all five numbered requests and three recipients’ questions render in order.
- [x] Check each new factual claim against its cited source, including units, hardware count and benchmark scope. Verify local footnote definitions, rendered links, and the paths already shared with readers.
- [x] Compare the complete diff with the published baseline, confirm that the essay, painting and license are unchanged, and run `git diff --check`.
- [x] Present the candidate for owner review.
- [ ] Publish the reviewed candidate with `git deliver-pr`.

The letter reproduces the approved paragraph from issue #5 exactly once. Pandoc rendered the documents in GitHub Flavored Markdown. All 26 footnote calls resolve, and the links to the letter, policy paper, and essay still use their published paths. The essay, painting, and license match the published baseline byte for byte. The hardware evidence comes from Dagdigian’s published measurements. The public royalty rate remains for Congress to set.

## Approval

On 2026-12-06 David reviewed the plan at `1a62dd3` and authorized the editorial work in chat with “LGTM. Let's run.” The edited documents await his review.

On 2026-12-06 David approved citing the MIT research after the Mac Studio example and asked for corresponding revisions to the reading guide and letter. The paper cites the original benchmark comparison and the authors’ follow-up on task length. The guide illustrates independence with a library’s local archives. The letter asks Congress to protect a user’s copy after a service closes and require public contracts to let agencies continue operating independently.

David reviewed the letter and policy paper, requested a shorter account of Huang’s testimony and Cass’s argument, and authorized preparing the revised documents for publication. The paper now ends with the remedies Congress should make enforceable.

David approved adding the initial delivery policy and a GitHub Actions workflow to this PR. The local gate and the PR job both render tracked Markdown with Pandoc and check repository links, heading anchors, and footnote references. The policy uses the existing `Schedule: David-Noble-at-work` project.
