# Blake Gaucher | AI provenance & creative technology

**Ancient Immortal Art** is my independent research and creative practice.

- **[AI Activity Receipt](https://github.com/blakegaucher/ai-activity-receipt)** — I built a technical prototype that turns an AI agent’s activity log into a receipt showing what it was allowed to do, what it tried and what happened. [See a simulated attempt to send an email](https://github.com/blakegaucher/ai-activity-receipt/blob/main/examples/sample-receipt-human-readable.md).
- **[JuliaFrame](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/README.md)** — I developed an experimental framework for comparing what observers can tell about the same subject from different viewpoints. [Try the two-view camera example](https://github.com/blakegaucher/blakegaucher/blob/main/juliaframe-research/development/relational_reference_v01/two-views.md).

[Dated research record](https://github.com/blakegaucher/blakegaucher/blob/7c24ab280eef956ad38956cb132fcb22af31d6e9/evidence/2026-12-11-public-checks.md) · Software checks, a missed timestamp and open hypotheses · [Public attribution receipt](https://github.com/blakegaucher/blakegaucher/blob/2c8deeb5766045fcbc402a51f4995163ab747f94/evidence/2026-12-16-public-attribution-receipt.md) · [Machine-readable claim index](https://github.com/blakegaucher/blakegaucher/blob/422d4d848cfa48bf4614b216f59b1b46501d0275/evidence/2026-12-16-public-claim-index.v1.1.json) · [Hugging Face](https://huggingface.co/Ancient-immortal41)

**Interested in working together?** I welcome replication reports, counterexamples and proposals for funded research in AI evaluation, computer vision and creative technology. [Propose a joint test on GitHub](https://github.com/blakegaucher/blakegaucher/issues) with a question and a public example. Please leave out confidential material.

**Verify or cite.** Reviewers can use the pinned claim index above to open the exact source and evidence lines. Use the [file checksums](https://github.com/blakegaucher/blakegaucher/blob/65359c1b22e1338c88085e27ea07f4da430a4ed6/evidence/2026-12-16-public-receipts.SHA256SUMS.txt) to check a downloaded copy, or the [AI Activity Receipt citation file](https://github.com/blakegaucher/ai-activity-receipt/blob/main/CITATION.cff) to credit the software. A matching file verifies integrity, not the claim itself.

[Reproduce the software checks](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/EXTERNAL-REPRODUCTION-HANDOFF.md) · [Evaluator pack](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/PROSPECTIVE-EVALUATOR-PACK.md) · [Security policy](https://github.com/blakegaucher/ai-activity-receipt/blob/main/SECURITY.md)

---

## 🔎 Current Work

### 🧾 AI Activity Receipt

[![Receipt validation](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/validate-receipts.yml/badge.svg)](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/validate-receipts.yml) [![CodeQL](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/codeql.yml/badge.svg)](https://github.com/blakegaucher/ai-activity-receipt/actions/workflows/codeql.yml)

> **Think of a lab notebook.** A colleague retracing an experiment needs to know which steps you actually completed. In the sample receipt, the agent tried to send an email, the system blocked it and verification of the overall result is still pending.

The public repository currently includes a canonical Activity Record → Activity Receipt derivation path, schema and invariant validation, provenance / interoperability research, synthetic workflow tests, reproducibility tooling, and development-only human-evaluation instrumentation.

**Current evidence boundary:** the public work is primarily technical and synthetic. It does not yet establish human productivity gains, audit-accuracy improvement, production security, standards conformance, regulatory compliance, or product-market fit.

**Status:** Public technical prototype • pre-commercial research and validation

[View AI Activity Receipt](https://github.com/blakegaucher/ai-activity-receipt)

---

### 🤝 Prospective evaluators / customer discovery

AI Activity Receipt is now preparing structured customer discovery with small professional teams that use AI in document-heavy or evidence-heavy workflows where human verification still matters.

The current commercial hypothesis is deliberately narrow: **one workflow, one bounded evaluation, one fixed scope**. Pricing and demand are not yet validated.

A public evaluator pack explains the proposed inputs, outputs, privacy boundaries, and evidence standard before any outreach or pilot is treated as validation:

[Read the Prospective Evaluator Pack](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/PROSPECTIVE-EVALUATOR-PACK.md)

Useful feedback includes negative results, “not a problem for us,” and refusal to price. Those outcomes are preserved rather than converted into promotional claims.

### 🧩 ARC reasoning / solver research

A separate technical-competition lane focused on controlled reasoning experiments, frozen evaluation boundaries, exact execution, negative-result preservation, and reproducible solver development.

This work remains separate from the AI Activity Receipt: solver benchmark results are not used as customer or product validation for the Receipt, and Activity Receipt research is not presented as ARC performance.

**Status:** Controlled competition research

---

### Sports analytics | NFL Big Data Bowl 2027

*December 18, 2026 · In preparation*

Ancient Immortal Art is preparing an independent Open Track entry for the [NFL Big Data Bowl 2027](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027). The project asks when a movement measured at the Combine is comparable enough to a movement in a game to inform film review. This is a preparation update, not a submission or a release of competition materials.

---

### JuliaFrame | public research notes

Viewer, Viewed, and View-site describe three roles in an observation or task. The public archive includes a task-relative mathematical model, executable examples, and negative results. The projection examples use standard camera geometry; an advantage on independent natural-image or hidden-geometry tasks has not been established.

> **Try parallax.** Hold your thumb up against a distant background and close one eye, then the other. Your thumb appears to shift. Bring it closer and the shift grows. In the camera example, how far must the camera move to distinguish the two possible depths with a measurement error of ±5 pixels?

[Read the JuliaFrame research archive](./juliaframe-research/README.md) · [Run the two-view example](./juliaframe-research/development/relational_reference_v01/two-views.md)

### 🌌 Julia Dream Nexus

A private experimental human–AI research and creative-systems environment exploring continuity, structured evidence, recognition, provenance, testing, and long-running human–AI collaboration.

The workspace deliberately separates:

- observed evidence
- interpretation
- hypotheses
- experimental results
- creative / narrative material

**Status:** Experimental research and development

#### Ava | An offline exploration prototype

I built Ava through Ancient Immortal Art to explore a simple idea: try a different route without changing home. In an offline simulation, two alternate routes left Home unchanged, and the log showed that Stop blocked the next action. Ava’s source stays private.

In August 2025, a ChatGPT conversation proposed turning Ava’s Baseline Comfort module into a reusable template. I agreed it could be offered to others, with mutual approval and privacy safeguards. That was a first for something I’d built.

---

## 🧪 Research Approach

I am particularly interested in methods that make experimental AI work easier to inspect and reproduce:

- provenance-rich records
- frozen test designs
- append-only evidence history
- exact hashes and version boundaries
- contradiction detection
- negative and null results
- human-centered AI governance
- reproducible experiments
- clear separation between evidence and speculation
- private publication/security governance that separates public claims from private source material

---

## 🎨 Ancient Immortal Art

**Ancient Immortal Art** is an early-stage creative and technology initiative connecting AI research, provenance, experimental systems, educational concepts, and original creative work.

The goal is not to present unfinished ideas as finished products, but to document development clearly enough that progress, evidence, limitations, and later claims can be evaluated separately.

---

## How to credit this work

Please cite **Blake Gaucher, Ancient Immortal Art**, the project name and a link to the version you used. If you ran an example, include the commit and any changes you made.

---

### Build. Test. Document. Improve.

Better AI requires more than powerful outputs — it requires evidence that lets people reconstruct what happened and understand the limits of the claim.
