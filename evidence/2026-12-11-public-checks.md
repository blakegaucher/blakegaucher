# Blake Gaucher | What the public examples show

**Ancient Immortal Art · 11 December 2026 · Record 01**

Two questions connect my projects. What can another person verify from an AI activity log? And what extra observation would let them distinguish between two explanations for an image?

[AI Activity Receipt](https://github.com/blakegaucher/ai-activity-receipt/blob/59254302cac96253e6df2fd36c069306433e8e6b/README.md) is a technical prototype. [JuliaFrame](https://github.com/blakegaucher/blakegaucher/blob/a385d4d1fa6fa126d77496103a0cd6dfa2563f1a/juliaframe-research/README.md) is experimental work. I welcome [written replication reports and proposals for joint tests](https://github.com/blakegaucher/blakegaucher/issues). Please use public examples only.

## 01 · An attempted email is different from a sent email

In the [sample receipt](https://github.com/blakegaucher/ai-activity-receipt/blob/59254302cac96253e6df2fd36c069306433e8e6b/examples/sample-receipt.json), the agent had permission to read and analyze. It tried to send an email. The system blocked the attempt, and verification remained pending. A receipt can faithfully describe a blocked action.

Compare that with the [inconsistent record](https://github.com/blakegaucher/ai-activity-receipt/blob/59254302cac96253e6df2fd36c069306433e8e6b/examples/invalid-completed-with-denied-authorization.json), where the authorization says “denied” but the consequential action says “completed.” The [validator](https://github.com/blakegaucher/ai-activity-receipt/blob/59254302cac96253e6df2fd36c069306433e8e6b/validate_receipts.py) flagged the contradiction under rule INV-03. These are synthetic inputs. The receipt describes a record and cannot establish what happened outside that record.

| Local check | Observed outcome |
| --- | --- |
| [Public fixture list](https://github.com/blakegaucher/ai-activity-receipt/blob/59254302cac96253e6df2fd36c069306433e8e6b/examples/fixture-manifest.json) with the date-time checker present | **21 of 21** expectations matched. The validator accepted 2 examples and rejected 19 by design. |
| Same list without the date-time checker in this environment | **20 of 21** matched. The [timestamp without an offset](https://github.com/blakegaucher/ai-activity-receipt/blob/59254302cac96253e6df2fd36c069306433e8e6b/examples/invalid-date-time-without-offset.json) escaped the expected rejection. |
| [Receipt derivation self-test](https://github.com/blakegaucher/ai-activity-receipt/blob/59254302cac96253e6df2fd36c069306433e8e6b/derive_receipt.py) | The output matched the expected receipt for a separate synthetic record. |

**Why the difference matters.** The same example can yield a different result when a dependency is missing. The base environment used Python 3.12.16 and jsonschema 4.26.0. Adding rfc3339-validator 0.1.4 and six 1.17.0 from the [dependency list](https://github.com/blakegaucher/ai-activity-receipt/blob/59254302cac96253e6df2fd36c069306433e8e6b/requirements-lock.txt) enabled date-time checking. Removing that pair from the import path reproduced the miss. The project already specifies format checking. This was a selective local run, not the full continuous integration suite.

**Open question.** Can people distinguish attempted, blocked and completed actions more accurately with a receipt than with the same information in a raw log? A comparison would need equal evidence in both conditions and a scoring rule set before seeing the answers. The software tests provide no estimate of human benefit.

## 02 · When does another viewpoint help?

My [Viewer, Viewed and View-site framing](https://github.com/blakegaucher/blakegaucher/blob/40f8a2ba4d01cbc2c7a6853f6fd8351bac2cb0b4/juliaframe-research/theories/2026-11-29-owner-clarification-supplement.md) asks who or what observes, what is observed and under what conditions. The [two-view example](https://github.com/blakegaucher/blakegaucher/blob/40f8a2ba4d01cbc2c7a6853f6fd8351bac2cb0b4/juliaframe-research/development/relational_reference_v01/two-views.md) uses standard camera geometry. Two possible depths produce the same first pixel. After the camera moves one unit sideways, the predicted horizontal positions are 400 and 440 pixels.

| Second reading | Candidates consistent with the reading |
| --- | --- |
| 400 ± 5 pixels | Near only |
| 420 ± 20 pixels | Both |
| 420 ± 5 pixels | Neither |

For this example the predicted positions separate by 40 pixels per scene unit of sideways motion. At ±5 pixels, the two possible ranges just touch at a displacement of 0.25 units. A **larger** displacement makes them disjoint. The result assumes fixed calibration and orientation, the same mark in both views and the stated error bound.

The local rerun passed **13 of 13** [worked-example checks](https://github.com/blakegaucher/blakegaucher/blob/40f8a2ba4d01cbc2c7a6853f6fd8351bac2cb0b4/juliaframe-research/development/relational_reference_v01/two-views.md), **34 of 34** [reference tests](https://github.com/blakegaucher/blakegaucher/blob/40f8a2ba4d01cbc2c7a6853f6fd8351bac2cb0b4/juliaframe-research/development/relational_reference_v01/test_reference.py) and **12 of 12** [December mathematical checks](https://github.com/blakegaucher/blakegaucher/blob/40f8a2ba4d01cbc2c7a6853f6fd8351bac2cb0b4/juliaframe-research/development/2026-12-08-reference-checks.py). These groups cover different parts of the software. They do not count as independent field observations.

## 03 · Questions to revisit

The [November 29 register](https://github.com/blakegaucher/blakegaucher/blob/a385d4d1fa6fa126d77496103a0cd6dfa2563f1a/juliaframe-research/README.md) documents these proposals by Blake Gaucher. The [prediction audit](https://github.com/blakegaucher/blakegaucher/blob/a385d4d1fa6fa126d77496103a0cd6dfa2563f1a/juliaframe-research/verification/2026-11-29-prediction-audit.md) records the limits of the available evidence.

| Proposal | What the record supports | What could change the assessment |
| --- | --- | --- |
| Eagle–Cup-in-Hand · Can a small formation help predict a larger one? | Documented hypothesis. The audit lacked a prediction paired with an unseen larger image. | Freeze the predicted outline before revealing a larger frame. Compare its error with matched alternative outlines, including failures. |
| DGAP-3D · Can a vein on one surface predict its location on another? | Proposed test. The audit lacked a fresh physical reveal. | Record a location and tolerance before a separate surface is photographed. Compare the miss distance with straight-line continuation. |
| Can a partial oval predict the missing section? | The historical audit reports **19 of 100** segment checks passed. **0 of 20** candidate ovals passed all five. This result was reviewed here, not rerun. | Repeat on previously unseen image families with fixed rules. Multiple segments from one oval are related observations. |

The oval result weighs against dependable whole-oval completion in that test. It does not directly test the two other proposals.

## Reproduce the software checks

Use the two existing repositories at the revisions below. Run each group from its own repository root with Python 3. For the first group, use an isolated environment with the project's declared dependencies and confirm date-time checking is active.

**[AI Activity Receipt](https://github.com/blakegaucher/ai-activity-receipt/tree/59254302cac96253e6df2fd36c069306433e8e6b)**

```sh
git rev-parse HEAD
# 59254302cac96253e6df2fd36c069306433e8e6b
python3 -c "from jsonschema import FormatChecker; assert 'date-time' in FormatChecker().checkers"
python3 validate_receipts.py
python3 derive_receipt.py --self-test
```

**[JuliaFrame in the profile repository](https://github.com/blakegaucher/blakegaucher/tree/40f8a2ba4d01cbc2c7a6853f6fd8351bac2cb0b4)**

```sh
git rev-parse HEAD
# 40f8a2ba4d01cbc2c7a6853f6fd8351bac2cb0b4
python3 -m unittest discover -s juliaframe-research/development/relational_reference_v01 -p test_reference.py -v
python3 juliaframe-research/development/2026-12-08-reference-checks.py
cd juliaframe-research/development/relational_reference_v01
python3 -m doctest -v two-views.md
```

For a follow-up, give the record number, project version, expected result, observed result and any disagreement. Use the [security policy](https://github.com/blakegaucher/ai-activity-receipt/blob/59254302cac96253e6df2fd36c069306433e8e6b/SECURITY.md) for sensitive reports.

**Credit** · Blake Gaucher, Ancient Immortal Art, *What the public examples show*, Record 01. ChatGPT/Codex assisted with code, examples, verification and editing. The linked versions document what was recorded. They establish neither first discovery nor independent scientific validation. Later results should cite this record and state what changed.
