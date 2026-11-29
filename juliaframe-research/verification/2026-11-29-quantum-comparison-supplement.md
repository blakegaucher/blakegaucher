# Comparison side note: relational roles and three-qubit research

**Research author:** Blake Gaucher · Ancient Immortal Art | JuliaFrame  
**Prepared with:** ChatGPT/Codex assistance  
**Date:** 29 November 2026 · release JF-2026-11-29-02  
**Purpose:** credited comparison, not a claim of shared discovery or endorsement.

## The recovered source

The November 26, 2026 [news article](https://quantumzeitgeist.com/cnrs-three-qubit-systems-way-measure/) points to Sylvain Carrozza, Johann Chevrier and Luca Lionni, *Detection of genuine multipartite entanglement by means of entanglement monotones*, [arXiv:2611.27660v1](https://arxiv.org/html/2611.27660v1). The primary paper was read for this comparison; the news story is a discovery pointer.

The preprint studies certificates for irreducible multipartite entanglement. Its stated no-go result concerns joint requirements on entanglement functions. It develops certificates after changing the allowed operations. It reports a complete detection result for pure three-qubit states. These are the authors' results; we have not reproduced their new functions or proofs.

In the paper's notation, the target conditions for a function $\mathcal S$ include

$$
\psi\longrightarrow_{\mathrm{LO}}\phi
\ \Rightarrow\ \mathcal S(\phi)\leq\mathcal S(\psi),
$$

$$
\mathcal S(\psi\otimes\chi)\leq\mathcal S(\psi)+\mathcal S(\chi),
\qquad
\mathcal S(\psi)=0\ \text{for biseparable }\psi.
$$

These express local-operation monotonicity, tensor-product subadditivity and a zero condition. LOCC additionally permits classical communication. The obstruction and replacement functions belong to the cited paper; the three conditions are not JuliaFrame's three roles.

The HTML/arXiv header reports November 20, 2026. The retrieved unversioned PDF displays an internal date of November 23. Both are recorded as source metadata, not silently conflated. JuliaFrame's inspected public release is November 29. The earlier 2025 naming excerpt does not establish priority for this quantum result.

## Mathematical objects differ

JuliaFrame uses a role assignment $\tau=(v,o,s)$. A pure three-qubit state is a normalized vector

$$
|\psi\rangle\in\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2.
$$

One is a task schema; the other is a quantum state space. Three labels do not define a tensor factorization, dynamics, a measurement operator or experimentally accessible correlations.

| JuliaFrame term | Possible technical language | Comparison limit |
| --- | --- | --- |
| Viewer | Selected reference, observer description or acting reference | Not automatically a quantum subsystem. |
| Viewed | Subject, target or modeled object | Not automatically a qubit or state vector. |
| View-site | Context, coordinate convention or task boundary | Not automatically a Hilbert-space factor. |
| Home perspective | Declared reference configuration | A camera pose is not a local unitary transformation. |
| Unknown until played | Unresolved role values or candidate set | Epistemic uncertainty does not specify wavefunction collapse. |
| Three defined boundaries | A three-role schema with declared domains | Role count alone does not certify physical entanglement. |

The useful connection is methodological: define mathematical objects, allowed changes and a criterion that distinguishes cases. This is a comparison of research discipline, not an equivalence of physical theories.

## A standard numerical contrast

For **normalized pure three-qubit vectors only**, let $\rho_i$ be the one-qubit reduced density matrix for party $i$. The elementary diagnostic

$$
D(\psi)=4\min_{i\in\{A,B,C\}}\det(\rho_i)
$$

is positive in exact arithmetic exactly when the pure state is entangled across every one-versus-two cut. The reason is that a normalized $2\times2$ reduction has determinant zero exactly when its rank is one; a pure bipartite state has a rank-one reduction exactly when it is a product state. This is standard linear algebra, not a new JuliaFrame entanglement measure. No subadditivity or operation-monotonicity theorem is asserted for this diagnostic.

The familiar GHZ and W examples have a long prior literature, including [Dür, Vidal and Cirac (2000)](https://arxiv.org/abs/quant-ph/0005115). They are used here as standard fixtures.

| Constructed state | Expected diagnostic | Lesson |
| --- | ---: | --- |
| $\lvert 000\rangle$ | $0$ | Three subsystems can be fully separable. |
| Bell pair on $AB$, product state on $C$ | $0$ | A connected pair does not imply all-party entanglement. |
| $(\lvert 000\rangle+\lvert 111\rangle)/\sqrt{2}$ | $1$ | Standard GHZ fixture. |
| $(\lvert 001\rangle+\lvert 010\rangle+\lvert 100\rangle)/\sqrt{3}$ | $8/9$ | Standard W fixture. |

The [new teaching code](../development/relational_reference_v01/quantum_contrast.py) calculates these reductions and checks phase/local-basis invariance. It does **not** implement the new preprint's entanglement functions. Near-zero floating-point values need numerical care. The input must be pure and normalized.

A mixed-state counterexample explains the domain restriction: the separable state $I_8/8$ has maximally mixed single-qubit reductions, so inserting those determinants naively gives $1$. That would be a false positive. The reference code rejects a density-matrix input instead of treating this as a mixed-state detector.

## Accurate publication language

Suggested wording for JuliaFrame:

> Blake Gaucher has publicly documented Viewer–Viewed–View-site as JuliaFrame's three-role framework. A new mathematical note gives task-dependent coordinate examples, uncertainty representations and reproducible synthetic checks. Whether the framework improves empirical prediction or recognition remains to be tested.

This statement refers to the public [November 29 archive](https://github.com/blakegaucher/blakegaucher/tree/a385d4d1fa6fa126d77496103a0cd6dfa2563f1a/juliaframe-research) and the separately dated supplement. It does not imply that the quantum paper validates JuliaFrame, that the researchers used Blake's framework, or that JuliaFrame previously published their theorem. The standalone JuliaFrame note can be read without this comparison; this side note retains attribution because it discusses others' research.

## Expression, credit and reuse

[Canadian government copyright guidance](https://ised-isde.canada.ca/site/ised/en/about-copyright) distinguishes ideas and facts from their protected expression. The primary preprint's HTML lists [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/), whose redistribution conditions include attribution, noncommercial use and restrictions on sharing adapted material.

This note uses original exposition, original teaching code and source links. It does not reproduce source figures or distribute an edited version of the paper. Citation also provides scientific credit; omitting a name would not turn an imported theorem into an original result. This limited review does not settle patent rights or all rights in a particular future implementation.

## Collaboration

Blake Gaucher welcomes written proposals for independent review, reproducible tests and funded or paid research around a precisely scoped task. Use the [public repository](https://github.com/blakegaucher/blakegaucher/issues) to describe the question, materials, deliverable and resources. Detailed anchors and private experimental targets require an agreed disclosure scope.

