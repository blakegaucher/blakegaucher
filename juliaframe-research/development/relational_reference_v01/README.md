# Relational reference examples v0.1

Created November 29, 2026 for Blake Gaucher / Ancient Immortal Art | JuliaFrame, with ChatGPT/Codex assistance.

These deliberately small, dependency-free Python examples accompany the [mathematical note](../../theories/2026-11-29-relational-mathematics-v0.1.md). They use **standard** projective geometry, coordinate changes, set filtering and pure-state linear algebra. No protected anchor geometry, source image, private implementation or sealed target is included.

| File | Purpose |
| --- | --- |
| [reference.py](reference.py) | Three-role projection example, candidate-set restriction and offline CNC displacement. |
| [quantum_contrast.py](quantum_contrast.py) | Standard pure-three-qubit diagnostic; an educational contrast, not the cited paper's new functions. |
| [test_reference.py](test_reference.py) | Analytic fixtures, invariance checks, invalid inputs and limiting counterexamples. |

From the repository root, using Python 3:

```sh
python3 -m unittest discover -s juliaframe-research/development/relational_reference_v01 -p test_reference.py -v
```

The suite has **34 tests**: 10 projection, nine candidate/boundary, six CNC geometry and nine standard quantum contrast checks. Fixed random seed 20261129 supplies 120 coordinate-reexpression fixtures inside one property test; those are not 120 independent physical trials. The recorded execution used Python 3.12.14.

The code calculates numbers only. It has no network or machine-control interface. A passing result demonstrates consistency with the specified synthetic examples. It does not establish JuliaFrame's empirical recognition advantage, hidden-depth inference, physical causation, universal minimality, or quantum equivalence.

The standard quantum diagnostic accepts a normalized pure vector of length eight. It is not a mixed-state witness and does not certify a new operation-monotonicity or subadditivity result. No repository-wide license is changed by this supplement.

## Collaboration

Blake Gaucher welcomes written proposals for independent review, reproducible tests and funded or paid research around a precisely scoped task. Use the [public repository](https://github.com/blakegaucher/blakegaucher/issues) to describe the question, materials, deliverable and resources. Detailed anchors and private experimental targets require an agreed disclosure scope.

