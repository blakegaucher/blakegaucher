# Blake Gaucher | AI provenance & creative technology

**ᑊᓬᐁᐠ ᑰᓭ** *(tentative Woods Cree phonetic rendering of Blake Gaucher; fluent-speaker corrections welcome).*

**Hello · tânisi · ᑖᓂᓯ**

*English · Plains Cree (Roman orthography) · Plains Cree (syllabics).* [Greeting reference](https://itwewina.altlab.app/word/t%C3%A2nisi@phrase/) · [Parallel-script source](https://creeliteracy.org/2016/10/07/sylvia-mcadam/)

I build tools for auditing AI claims and study how visual patterns transfer to new settings. I publish under **Ancient Immortal Art**.

## Explore the portfolio

- [Interactive portfolio](https://blake-gaucher.suedecarnation4.chatgpt.site)
- [Studio storefront](https://blake-gaucher.suedecarnation4.chatgpt.site/store)
- [Kaggle catalogue](https://github.com/blakegaucher/blakegaucher/blob/main/KAGGLE.md)
- [12 interactive geometry examples](https://blake-gaucher.suedecarnation4.chatgpt.site/lab.html)
- [Verify a claim](https://blake-gaucher.suedecarnation4.chatgpt.site/verify.html)

## Featured projects

- **[AI Activity Receipt](https://github.com/blakegaucher/ai-activity-receipt)** · I build software for auditing AI agent actions. A receipt links the requested operation, its authorization, the recorded outcome and supporting evidence. [Inspect a simulated blocked action](https://github.com/blakegaucher/ai-activity-receipt/blob/main/examples/sample-receipt-human-readable.md).

- **[JuliaFrame](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/README.md)** · I study how camera pose, scene geometry and measurement error affect what a viewer can infer. [Try a two-view depth calculation](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/development/relational_reference_v01/two-views.md).

- **[101 Learn](https://blake-gaucher.suedecarnation4.chatgpt.site/101-learn)** · A video review workflow for comparing fixed frame checkpoints with cue-based review. The free worked example shows why unreviewed intervals should stay marked as gaps.

- **[Kaggle research](https://www.kaggle.com/blakegaucher)** · Three submitted writeups and two scored entries on coding-agent audits, sports analytics, visual reasoning and integer-program synthesis. [Read the methods, results and limitations](https://github.com/blakegaucher/blakegaucher/blob/main/KAGGLE.md).

## Try a research example

**[What can a change of view prove?](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/theories/2026-12-18-what-a-view-can-prove.md)** A two-point alignment can predict a hidden third point. Permit a mirror image and a second answer fits. Explore 12 worked questions with equations, counterexamples and [reproducible checks](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/verification/2026-12-18-worked-checks.md).

**Exploratory imaging and perception methods.**

Can a change of scale imitate growth? [Compare two fictional imaging records](https://blake-gaucher.suedecarnation4.chatgpt.site/imaging.html).

Can a cue increase reports without improving detection? [Explore pareidolia and response bias](https://blake-gaucher.suedecarnation4.chatgpt.site/perception.html).

Both are research proposals with synthetic examples, not clinical tools. Please keep all patient information out of public discussions.

**Try a review.**

[Did the agent send the report?](https://blake-gaucher.suedecarnation4.chatgpt.site/#work) Make your call, then [inspect the evidence](https://blake-gaucher.suedecarnation4.chatgpt.site/verify.html#AIAR-01). For another example, try [Julia’s field guide on Hugging Face](https://huggingface.co/spaces/Ancient-immortal41/Julia-Field-Guide). It uses prepared answers and a fictional publishing decision.

## Find me and verify my work

- [LinkedIn](https://www.linkedin.com/in/blake-gaucher-598998404/)
- [Hugging Face profile](https://huggingface.co/Ancient-immortal41)
- [Ancient Immortal Art on Instagram](https://www.instagram.com/ancientimmortalart/)
- [Julia studio guide on Instagram](https://www.instagram.com/julia.ancientimmortalart/)
- [Evidence and attribution](#how-to-credit-this-work)

## Interested in working together?

I welcome replication reports, counterexamples and proposals for funded research in AI evaluation, computer vision and creative technology. [Propose a joint test on GitHub](https://github.com/blakegaucher/blakegaucher/issues) with a question and a public example. Please leave out confidential material.

For a bounded review of a public release or pull request, see the [release evidence review pilot](https://blake-gaucher.suedecarnation4.chatgpt.site/#collaborate). The scope is agreed privately before any payment; this is documentary review, not certification or a security audit.

- [Reproduce the software checks](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/EXTERNAL-REPRODUCTION-HANDOFF.md)
- [Evaluator pack](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/PROSPECTIVE-EVALUATOR-PACK.md)
- [Security policy](https://github.com/blakegaucher/ai-activity-receipt/blob/main/SECURITY.md)

---

## Current work

### AI Activity Receipt

[![Receipt validation](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/validate-receipts.yml/badge.svg)](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/validate-receipts.yml) [![CodeQL](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/codeql.yml/badge.svg)](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/codeql.yml) [![Read-only endpoint tests](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/readonly-pilot.yml/badge.svg?branch=main)](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/readonly-pilot.yml)

**A practical check.** Can a reviewer tell whether an agent had authority to complete a task? In the [sample receipt](https://github.com/blakegaucher/ai-activity-receipt/blob/main/examples/sample-receipt-human-readable.md), the agent attempted to send an email. Authorization was denied, the action was blocked and verification remained pending.

For a consequential completion, [rule INV-03](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/INVARIANTS.md) requires recorded approval, the operation within scope and an approval time no later than the action.

Those are necessary checks on a record. An external event still needs independent evidence. [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) supplies a useful comparison for representing activities, entities and agents.

**Technical prototype.** The software derives receipts from canonical activity records and tests schemas and invariants against synthetic cases. Human benefit, commercial value, security, standards conformance and legal compliance remain unproven.

**[Gemma 4 Developer Agent Paper Track](https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/auditing-coding-agents-with-verifiable-activity-re)** · On 34 fictional cases, a conservative policy matched 18 authored decisions but accepted none of the eight supported claims. An audit that never accepts a claim can look safe while sending every case back for review or rejection.

### Prospective evaluators

I’m interested in how small teams verify AI-assisted reports. The [evaluator pack](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/PROSPECTIVE-EVALUATOR-PACK.md) outlines a single workflow, a bounded evaluation and what to exclude for confidentiality. A finding that the workflow saves no time would be useful. Pricing and demand remain unvalidated.

### ARC reasoning and solver research

I use local object anchors and bounded program search to make candidate rules inspectable. The [Paper Track study](https://www.kaggle.com/competitions/arc-prize-2026-paper-track/writeups/anchor-composition-reasoning-for-arc-agi-2) reported 9 exact solutions in a development set of 600 tasks. The [separate ARC-AGI-2 code entry](https://www.kaggle.com/blakegaucher/competitions) scored 0.00 on Kaggle. Matching demonstrations exactly still leaves a generalization problem.

---

### Sports analytics | NFL Big Data Bowl 2027

**Open Track · Submitted December 18, 2026 (Toronto)**

**Does Speed Retention Through a Combine Cut Carry Over to NFL Routes?** · [Open the public source appendix](https://www.kaggle.com/code/blakegaucher/acma-combine-cut-speed-retention-v0-3-1?scriptVersionId=384710418)

I measured local retention as $\ln(v_{\mathrm{exit}}/v_{\mathrm{entry}})$. The outcome was each receiver’s median log speed ratio on eligible game routes. Models used Combine measurements only, with the same receivers held out for every comparison.

Across **57 receivers**:

- Adding retention to conventional tests, entry speed and turn angle moved mean absolute error from **0.0565404 to 0.0565550**.
- The paired improvement was **−0.0000146**.
- The conditional 95% interval ran from **−0.0013223 to +0.0012822** with predictions held fixed.

The finding is inconclusive. It neither demonstrates equivalence nor supports a player grade.

**Film question.** Does the clip show the intended break and the exit, or only the sharpest visible turn? Compare similar approach speeds and turn angles before interpreting the movement. This is a proposed review step. [Dos’Santos et al.](https://pubmed.ncbi.nlm.nih.gov/30094799/) review why those conditions matter.

[Public source appendix, version 1](https://www.kaggle.com/code/blakegaucher/acma-combine-cut-speed-retention-v0-3-1?scriptVersionId=384710418) · Unexecuted adaptation of the completed analysis. [NFL Big Data Bowl 2027 data](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/data) · [Data terms](https://creativecommons.org/licenses/by-nc/4.0/). No competition data files are distributed here.

---

### Santa 2026 | The Elf Calculator

**Scored · verified 25 December 2026 (Toronto)** · [Official competition leaderboard](https://www.kaggle.com/competitions/santa-2026/leaderboard)

Kaggle reports a best accepted score of **313,865 instructions** for Ancient Immortal Art, down from the earlier accepted 423,956 (25.97% fewer instructions). This is a competition score, not an award. Leaderboard position changes over time.

[Name That LLM](https://www.kaggle.com/competitions/name-that-llm) is ongoing and has no official score as of 25 December 2026; it is excluded from scored-entry counts.

### JuliaFrame | public research notes

My framework records three roles:

- The **Viewer** supplies the reference.
- The **Viewed** is the subject.
- The **View-site** defines the conditions.

With a calibrated camera, two different depths can produce the same first image. A second view can separate them if its predicted positions are farther apart than the combined error allowances.

**What remains open.** The [earlier contour test](./juliaframe-research/verification/2026-11-29-prediction-audit.md) found that 0 of 20 candidate ovals passed all five withheld-segment checks. Natural-image recognition and predictions about concealed surfaces still need independent testing.

- [Mathematical comparisons and worked examples](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/theories/2026-12-18-what-a-view-can-prove.md)
- [JuliaFrame research archive](./juliaframe-research/README.md)
- [Two-view example](./juliaframe-research/development/relational_reference_v01/two-views.md)

### Julia Dream Nexus

My private experimental workspace for human–AI collaboration keeps observations, interpretations, test results and creative narratives separate.

#### Ava | An offline exploration prototype

Ava explores whether a system can try alternate routes while preserving a fixed reference state. In an offline simulation, two alternate routes left the reference unchanged and a stop command blocked the next action. This is a [creator-reported prototype](https://github.com/blakegaucher/blakegaucher/blob/2c8deeb5766045fcbc402a51f4995163ab747f94/evidence/2026-12-16-public-attribution-receipt.md). Its source remains private.

---

## Research approach

For prospective tests I aim to record predictions before the reveal, preserve earlier versions and specify what would count against the claim. Ancient Immortal Art is an early-stage independent creative and technology practice.

*I use Julia, my ChatGPT assistant, for technical writing, code review and mathematical checks. I remain responsible for the research and conclusions.*

## How to credit this work

- [Dated research record](https://github.com/blakegaucher/blakegaucher/blob/7c24ab280eef956ad38956cb132fcb22af31d6e9/evidence/2026-12-11-public-checks.md) · Software checks, a missed timestamp and open hypotheses
- [Public attribution receipt](https://github.com/blakegaucher/blakegaucher/blob/2c8deeb5766045fcbc402a51f4995163ab747f94/evidence/2026-12-16-public-attribution-receipt.md)
- [Machine-readable claim index](https://github.com/blakegaucher/blakegaucher/blob/422d4d848cfa48bf4614b216f59b1b46501d0275/evidence/2026-12-16-public-claim-index.v1.1.json)

**[101 Learn activity receipt](https://github.com/blakegaucher/blakegaucher/blob/9905e535a125a5acf6cab19b2e356917acf3cd76/evidence/2026-12-20-101-learn-activity-receipt.md)** · Blake Gaucher’s public workflow definition, a reproducible clock example, and the scope of the proposed Time Dilation Code Sequencing Analysis study.

**Check a downloaded copy.** The [evidence guide](https://blake-gaucher.suedecarnation4.chatgpt.site/verify.html) links seven claims to thirteen passages across nine source files. Its [local file check](https://blake-gaucher.suedecarnation4.chatgpt.site/verify.html#compare) compares the index or receipt with the published SHA-256 digest in your browser.

**Verify or cite.** Reviewers can use the pinned claim index above to open the exact source and evidence lines. Use the [file checksums](https://github.com/blakegaucher/blakegaucher/blob/65359c1b22e1338c88085e27ea07f4da430a4ed6/evidence/2026-12-16-public-receipts.SHA256SUMS.txt) to check a downloaded copy, or the [AI Activity Receipt citation file](https://github.com/blakegaucher/ai-activity-receipt/blob/main/CITATION.cff) to credit the software.

A matching checksum verifies file integrity. Each claim still needs its own evidence.

Please cite **Blake Gaucher, Ancient Immortal Art**, the project name and a link to the version you used. If you ran an example, include the commit and any changes you made.
