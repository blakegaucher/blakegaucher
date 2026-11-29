# Verification

Evidence classes used in this archive:

| Class | Meaning |
| --- | --- |
| Documented original idea | A source records a proposition; authorship provenance still has its stated limits. |
| Observed phenomenon | A directly recorded feature or event with its source and acquisition limits. |
| Constructed demonstration | An illustrative or synthetic artifact; not a natural phenomenon. |
| Verified computational result | Exact software/input checks executed, with named scope and reproducibility limits. |
| Experimental hypothesis | A testable proposal with no qualifying result yet. |
| Independently reproduced finding | An independent party repeats the method; no JuliaFrame theory is assigned this class in this release. |
| External scientific convergence or divergence | A source-specific comparison; resemblance of language alone is not validation. |

Read the [session results](2026-11-29-results.md), [source index](2026-11-29-source-index.md), [prediction audit](2026-11-29-prediction-audit.md), [external comparison](2026-11-29-external-comparison.md), and [correction record](2026-11-29-corrections.md).

For release integrity, run from the repository root:

```sh
sha256sum -c juliaframe-research/verification/releases/2026-11-29/SHA256SUMS
```

The manifest covers the public release payload and the appended research README. It excludes itself and its release metadata, preventing circular hashes. It does not hash sealed reveal answers. Hash matches establish byte identity, not scientific validity or historical priority. Git author/committer dates are not certified historical conception timestamps.

## Collaboration invitation

Blake Gaucher welcomes written proposals for independent replication, computer-vision and optical-method review, research partnerships, sponsored experiments, and paid technical or creative research. Please open an issue in [this public repository](https://github.com/blakegaucher/blakegaucher/issues) with the research question, deliverable, resources and proposed terms. No partnership, funding, or endorsement is implied. Private assets and implementations require a separately agreed disclosure scope.


## Supplement and historical checksum scope

Read the [publication review](2026-11-29-publication-reanalysis.md), [quantum comparison side note](2026-11-29-quantum-comparison-supplement.md) and [supplemental correction log](2026-11-29-correction-supplement.md). The primary preprint has now been identified and read; the earlier comparison remains a dated account of the first session.

The earlier checksum command above applies to commit **a385d4d1fa6fa126d77496103a0cd6dfa2563f1a**. Append-only index updates change current file hashes, so check a historical manifest in a checkout of its matching publication commit. No old manifest was rewritten. For the new supplement at its publication commit, run:

```sh
sha256sum -c juliaframe-research/verification/releases/2026-11-29-supplement/SHA256SUMS
python3 -m unittest discover -s juliaframe-research/development/relational_reference_v01 -p test_reference.py -v
```

The supplement manifest covers its changed public payloads and excludes itself and its release metadata. The exact publication commit and readback are recorded in the session receipt.

