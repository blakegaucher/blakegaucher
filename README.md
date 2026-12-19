# Blake Gaucher | AI provenance & creative technology

I work under **Ancient Immortal Art**. My research asks what someone else can verify from an AI action record, a change of viewpoint or a movement trace.

- **[AI Activity Receipt](https://github.com/blakegaucher/ai-activity-receipt)** · I build software for auditing AI agent actions. A receipt links the requested operation, its authorization, the recorded outcome and supporting evidence. [Inspect a simulated blocked action](https://github.com/blakegaucher/ai-activity-receipt/blob/main/examples/sample-receipt-human-readable.md).
- **[JuliaFrame](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/README.md)** · I study how camera pose, scene geometry and measurement error affect what a viewer can infer. [Try a two-view depth calculation](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/development/relational_reference_v01/two-views.md).
- **[NFL Big Data Bowl 2027](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/writeups/acma-combine-to-nfl)** · I tested whether speed retention through a Combine cut helped predict movement on NFL routes. Across 57 receivers the added measurement showed no reliable gain.

**[What can a change of view prove?](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/theories/2026-12-18-what-a-view-can-prove.md)** A two-point alignment can predict a hidden third point. Permit a mirror image and a second answer fits. Explore 12 worked questions with equations, counterexamples and [reproducible checks](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/verification/2026-12-18-worked-checks.md).

[Hugging Face](https://huggingface.co/Ancient-immortal41) · [Evidence and attribution](#how-to-credit-this-work)

**Interested in working together?** I welcome replication reports, counterexamples and proposals for funded research in AI evaluation, computer vision and creative technology. [Propose a joint test on GitHub](https://github.com/blakegaucher/blakegaucher/issues) with a question and a public example. Please leave out confidential material.

[Reproduce the software checks](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/EXTERNAL-REPRODUCTION-HANDOFF.md) · [Evaluator pack](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/PROSPECTIVE-EVALUATOR-PACK.md) · [Security policy](https://github.com/blakegaucher/ai-activity-receipt/blob/main/SECURITY.md)

---

## Current work

### AI Activity Receipt

[![Receipt validation](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/validate-receipts.yml/badge.svg)](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/validate-receipts.yml) [![CodeQL](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/codeql.yml/badge.svg)](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/codeql.yml)

**A practical check.** Can a reviewer tell whether an agent had authority to complete a task? In the [sample receipt](https://github.com/blakegaucher/ai-activity-receipt/blob/main/examples/sample-receipt-human-readable.md), the agent attempted to send an email. Authorization was denied, the action was blocked and verification remained pending.

For a consequential completion, [rule INV-03](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/INVARIANTS.md) requires recorded approval, the operation within scope and an approval time no later than the action. Those are necessary checks on a record. An external event still needs independent evidence. [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) supplies a useful comparison for representing activities, entities and agents.

**Technical prototype.** The software derives receipts from canonical activity records and tests schemas and invariants against synthetic cases. Human benefit, commercial value, security, standards conformance and legal compliance remain unproven.

### Prospective evaluators

I’m interested in how small teams verify AI-assisted reports. The [evaluator pack](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/PROSPECTIVE-EVALUATOR-PACK.md) outlines a single workflow, a bounded evaluation and what to exclude for confidentiality. A finding that the workflow saves no time would be useful. Pricing and demand remain unvalidated.

### ARC reasoning and solver research

I study reproducible solver development with fixed evaluation boundaries and retained negative results. Solver performance is a separate research question from the usefulness of an AI activity record.

---

### Sports analytics | NFL Big Data Bowl 2027

**Open Track · Submitted December 18, 2026 (Toronto)**

[Does Speed Retention Through a Combine Cut Carry Over to NFL Routes?](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/writeups/acma-combine-to-nfl)

I measured local retention as $\ln(v_{\mathrm{exit}}/v_{\mathrm{entry}})$. The outcome was each receiver’s median log speed ratio on eligible game routes. Models used Combine measurements only, with the same receivers held out for every comparison.

Across **57 receivers**, adding retention to conventional tests, entry speed and turn angle moved mean absolute error from **0.0565404 to 0.0565550**. The paired improvement was **−0.0000146**. The conditional 95% interval ran from **−0.0013223 to +0.0012822** with predictions held fixed. The finding is inconclusive. It neither demonstrates equivalence nor supports a player grade.

**Film question.** Does the clip show the intended break and the exit, or only the sharpest visible turn? Compare similar approach speeds and turn angles before interpreting the movement. This is a proposed review step. [Dos’Santos et al.](https://pubmed.ncbi.nlm.nih.gov/30094799/) review why those conditions matter.

[Public source appendix, version 1](https://www.kaggle.com/code/blakegaucher/acma-combine-cut-speed-retention-v0-3-1?scriptVersionId=384710418) · Unexecuted adaptation of the completed analysis. [NFL Big Data Bowl 2027 data](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/data) · [Data terms](https://creativecommons.org/licenses/by-nc/4.0/). No competition data files are distributed here.

---

### JuliaFrame | public research notes

My framework records three roles. The **Viewer** supplies the reference, the **Viewed** is the subject, and the **View-site** defines the conditions. With a calibrated camera, two different depths can produce the same first image. A second view can separate them if its predicted positions are farther apart than the combined error allowances.

**What remains open.** The [earlier contour test](./juliaframe-research/verification/2026-11-29-prediction-audit.md) found that 0 of 20 candidate ovals passed all five withheld-segment checks. Natural-image recognition and predictions about concealed surfaces still need independent testing.

[Mathematical comparisons and worked examples](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/theories/2026-12-18-what-a-view-can-prove.md) · [JuliaFrame research archive](./juliaframe-research/README.md) · [Two-view example](./juliaframe-research/development/relational_reference_v01/two-views.md)

### Julia Dream Nexus

My private experimental workspace for human–AI collaboration keeps observations, interpretations, test results and creative narratives separate.

#### Ava | An offline exploration prototype

Ava explores whether a system can try alternate routes while preserving a fixed reference state. In an offline simulation, two alternate routes left the reference unchanged and a stop command blocked the next action. This is a [creator-reported prototype](https://github.com/blakegaucher/blakegaucher/blob/2c8deeb5766045fcbc402a51f4995163ab747f94/evidence/2026-12-16-public-attribution-receipt.md). Its source remains private.

---

## Research approach

For prospective tests I aim to record predictions before the reveal, preserve earlier versions and specify what would count against the claim. Ancient Immortal Art is an early-stage independent creative and technology practice.

*ChatGPT assisted with technical writing, verification examples and editing for this December 18 update.*

## How to credit this work

[Dated research record](https://github.com/blakegaucher/blakegaucher/blob/7c24ab280eef956ad38956cb132fcb22af31d6e9/evidence/2026-12-11-public-checks.md) · Software checks, a missed timestamp and open hypotheses · [Public attribution receipt](https://github.com/blakegaucher/blakegaucher/blob/2c8deeb5766045fcbc402a51f4995163ab747f94/evidence/2026-12-16-public-attribution-receipt.md) · [Machine-readable claim index](https://github.com/blakegaucher/blakegaucher/blob/422d4d848cfa48bf4614b216f59b1b46501d0275/evidence/2026-12-16-public-claim-index.v1.1.json)

**Verify or cite.** Reviewers can use the pinned claim index above to open the exact source and evidence lines. Use the [file checksums](https://github.com/blakegaucher/blakegaucher/blob/65359c1b22e1338c88085e27ea07f4da430a4ed6/evidence/2026-12-16-public-receipts.SHA256SUMS.txt) to check a downloaded copy, or the [AI Activity Receipt citation file](https://github.com/blakegaucher/ai-activity-receipt/blob/main/CITATION.cff) to credit the software. A matching checksum verifies file integrity. Each claim still needs its own evidence.

Please cite **Blake Gaucher, Ancient Immortal Art**, the project name and a link to the version you used. If you ran an example, include the commit and any changes you made.
