# JuliaFrame · Viewer, Viewed, and View-site

> you just define the viewer, the viewed, and the place to view it

Blake Gaucher, Ancient Immortal Art | JuliaFrame. [Read Blake’s words in context.](theories/2026-11-29-owner-clarification-supplement.md)

**[What can a change of view prove?](theories/2026-12-18-what-a-view-can-prove.md)** · December 18, 2026  
Predict a covered corner, move a light or check whether recurring angles really line up. The new note connects 12 questions to established methods, explicit assumptions and [arithmetic checks](verification/2026-12-18-worked-checks.md). Each empirical claim keeps its original evidence status.

Imagine two characters watching the same doorway. One stands in the hall and sees who enters. The other, inside the room, sees what the visitor is carrying. To describe either account, name the **Viewer** (whose account you are following), the **Viewed** (the visitor), and the **View-site** (the place and conditions from which the visitor can be seen). You can name those roles even while the visitor’s identity is unknown.

**What changes when the viewer moves?** In our camera example, a mark at either of two possible depths appears at the same pixel. Move the camera one unit to the right, keeping its direction and calibration fixed. The nearer candidate shifts 80 pixels to the left and the farther one shifts 40. One reading can now distinguish the candidates if it is precise enough. The geometry is standard. Blake’s contribution here is the way the three roles frame the question and make clear what information is missing. [Try the two-view example.](development/relational_reference_v01/two-views.md)

**Technical reader’s note.** Write the predicted horizontal readouts under two candidate depths as $u_1$ and $u_2$. If the second reading has a common bounded error of $\varepsilon$, candidate $i$ is compatible when $|u-u_i|\leq\varepsilon$. The two closed compatibility intervals are disjoint exactly when $|u_1-u_2|>2\varepsilon$. Here the predictions are 400 and 440 px: an allowance below 20 px rules out overlap, exactly 20 px admits both at 420 px, and a reading outside both intervals admits neither. This is an identifiability statement for two declared candidates under the stated calibration and correspondence assumptions, not a guarantee of depth recovery in natural scenes.

The camera calculation checks a constructed example. Recognition in natural images is a separate research question. In one earlier contour test, **0 of 20** candidate ovals passed all five withheld-segment checks. That result is part of the public record alongside the passing software tests. [Prediction audit](verification/2026-11-29-prediction-audit.md) · [Mathematical note](theories/2026-11-29-relational-mathematics-v0.1.md) · [Credited quantum comparison](verification/2026-11-29-quantum-comparison-supplement.md)

**Invitation.** Blake welcomes written replication reports and proposals for funded research. An accessible first contribution is to run the example and report the commit, Python version, expected and observed pixels, and any disagreement. [Open a discussion by filing a repository issue.](https://github.com/blakegaucher/blakegaucher/issues)

*Public introduction added November 29, 2026, with ChatGPT/Codex editorial and computational assistance.*

## JuliaFrame — public research register v0.1

Author of research propositions: Blake Gaucher (Ancient Immortal Art).
Prepared with ChatGPT assistance, 2026-11-29. This is a retrospective summary and prospective research register, not a peer-reviewed paper or certified historical timestamp.

## Research propositions and methods
- Curl Theory / perfect perspective: Viewer, Viewed and View-site form a relational description of observation. Historical lead: August 17, 2025; original export authentication pending.
- Three-Curl framework: investigate three-component relationships and whether joint representations improve predictions. Historical lead: September 2025; not a demonstration of quantum entanglement.
- Home perspective: establish a reproducible reference orientation, scale and viewing geometry.
- Observer-independent occurrence: ordinary physical processes can occur without conscious recognition; recording and interpretation can be separated. A camera is still a physical measurement interaction. Discussed November 27, 2026.
- Recursive triads: investigate whether each component can be subdivided into three useful relationships; do not assume 9, 27 or 81 checks are necessary. Discussed November 27, 2026.
- Cup-in-Hand anchor: use a stable reference geometry to compare perspective, rotation, scale and continuity.
- Woven Matrix / interval logic: investigate structured relationships and competing pathways for recognition and prediction.
- DGAP-3D Matrix Lock: predict concealed grain or vein continuity from visible evidence, freeze predictions before reveal and compare against baselines.
- Otter's Light Box: proposed optical geometry and reflection-based validation instrument; engineering acceptance pending.
- Eagle–Cup-in-Hand recursive composition: owner proposes smaller formations may compose larger formations across scales. Frequency-driven formation and universal applicability are untested physical hypotheses, not established laws.

## Prospective tests
1. Compare reference-aligned recognition with randomized orientation and matched controls on held-out images.
2. Compare recursive triadic representations with equally informative non-triadic controls, keeping all fundamental observation roles present.
3. Freeze concealed-geometry predictions before reveal; score spatial error against simple extrapolation and alternative models.
4. Test curvature and cross-scale similarities against matched null models and independently selected samples.
5. For frequency-driven formation, specify material, boundary conditions, excitation and predicted geometry before controlled experiments.

## Provenance and verification
Historical dates above are leads from conversation summaries, not independently authenticated exports. ChatGPT assisted in organizing these claims and proposing tests; it does not certify authorship, priority or physical validity. No experimental scores are asserted here without original evidence. GitHub publication records this version, not the earlier conception dates. Preserve original exports privately, hash approved evidence, and append corrections and dated results without silently replacing earlier claims. Do not expose sealed holdout answers, private records, credentials or unpublished implementation details.

## Collaboration
Independent replication, optical engineering, computer vision, funded research collaborations and paid technical development inquiries are welcome through the author's GitHub profile or Ancient Immortal Art. This register does not grant a license to private source materials.

## Dated release — 29 November 2026

The source-linked release **JF-2026-11-29-01** adds the three primary archive sections:

- [Theories](theories/README.md): original wording, historical limits and contribution register.
- [Development](development/README.md): recovered artifacts, work completed earlier and open dependencies.
- [Verification](verification/README.md): executed checks, negative results, prediction audit, sources and corrections.

The original v0.1 register above remains unchanged. Start with the [verification results](verification/2026-11-29-results.md). Blake Gaucher is the research author; this recovery and documentation were assisted by ChatGPT/Codex. Public release does not establish independent scientific validation or certified historical priority.


## Mathematical supplement — 29 November 2026

Release **JF-2026-11-29-02** adds:

- [Three roles, one defined situation](theories/2026-11-29-relational-mathematics-v0.1.md): standalone definitions, newly dated equations and worked examples.
- [Owner clarification](theories/2026-11-29-owner-clarification-supplement.md): simplicity, relational boundaries and initially unknown role values.
- [Attributed quantum comparison](verification/2026-11-29-quantum-comparison-supplement.md): the recovered article and primary paper, mathematical distinctions and careful publication wording.
- [Runnable reference examples](development/relational_reference_v01/README.md) and [publication review](verification/2026-11-29-publication-reanalysis.md): 34 synthetic tests, limiting counterexamples and a separate six-group Light Box rerun.

The equations and reference code are a November 29 formalization using standard mathematics. They do not establish a new physical law, quantum equivalence or certified historical priority. Each historical checksum manifest is evaluated at its matching release commit; see [verification](verification/README.md).

## Natural observation and calibrated reconstruction — 8 December 2026

Release **JF-2026-12-08-01** records Blake Gaucher's owner-approved research clarification:

- [Natural Observation–Calibrated Reconstruction Protocol and In–Eight–Out clarification](theories/2026-12-08-light-shadow-and-temporal-clarification.md): discover, calibrate, deconstruct, reconstruct, then predict and reproduce; separate Julia Recognition from the proposed Light & Shadow Intelligence module.
- [Runnable December 8 reference checks](development/2026-12-08-reference-checks.py): 12/12 local synthetic checks passed and reproduced the saved output; these are standard mathematical fixtures, not independent scientific validation.
- Project 101 Learn: restricted research by Blake Gaucher on time-interval sequencing. Further information is subject to owner approval, appropriate funding, organized collaboration and agreed confidentiality terms. Public scope corrected December 9, 2026. [AI-assisted confidence and development record](theories/2026-12-08-light-shadow-and-temporal-clarification.md#ai-assisted-confidence-and-development-record--december-9-2026): 52/52 study-preparation software tests passed in a historical automated run rechecked December 9; exploratory results remain mixed and scientific validation is open. Blake welcomes written funding and research collaboration inquiries.

The upward-facing U coupling and possible valves are part of Blake's proposed temporal architecture, not an established physical mechanism. The natural shadow protocol is a research proposal; no new physical experiment or deployed recognition module is claimed. Prior release records, negative controls and protected anchors remain unchanged.

