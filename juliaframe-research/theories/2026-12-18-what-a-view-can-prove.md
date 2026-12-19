# What can a change of view prove?

**Blake Gaucher · Ancient Immortal Art · JuliaFrame**  
Research note 02 · 18 December 2026 · With a [reproducible arithmetic check](../verification/2026-12-18-worked-checks.md)

Cover one corner of a printed triangle. Move the print, turn it and enlarge it. Can you mark the missing corner before lifting the cover?

Two visible points can be enough. Allow the print to flip over, and two different locations become possible. The drawing has stayed the same. **The answer depends on the transformations we allow.**

![Synthetic triangle test. A and B move from a horizontal segment of length four to a vertical segment of length eight. The third point is at (6,5) with a rotation, or (14,5) if a mirror is allowed.](2026-12-18-third-point.svg)

[Geometry](#geometry) · [Light and motion](#light-and-motion) · [Patterns](#patterns) · [Prediction](#prediction) · [Sources and scope](#sources-and-scope)

The [contribution register](2026-11-29-contribution-register.md) identifies the research questions by number. **Derived** means a conclusion follows from explicit assumptions. **Proposed** means a way to test an idea. **Observed** refers to a documented result with a stated scope. Each example below uses ordinary objects or invented coordinates.

## Geometry

### 1. Home perspective and Cup-in-Hand · T04, T09

**Derived.** For a two-dimensional card, represent a point $(x,y)$ by the complex number $x+iy$. For distinct reference points $A,B$ and a third point $C$, define its normalized position

$$
q=\frac{C-A}{B-A}.
$$

A direct similarity $z'=az+b$ with $a\ne 0$ is a rotation, uniform scale and translation. Subtraction removes $b$ and division cancels $a$. If the new endpoints are distinct, this gives a prediction for a point deliberately withheld from the fit.

$$
\widehat C'=A'+q(B'-A').
$$

Take $A=(0,0)$, $B=(4,0)$ and $C=(1,2)$. Then $q=0.25+0.5i$. With $A'=(10,3)$ and $B'=(10,11)$, the missing point is **(6,5)**. Reflection conjugates $q$, giving **(14,5)**. Both fit the same two visible points. The sign of the imaginary part records which side of the oriented line contains the point.

**What to check.** The two points used to align the views cannot independently test the fit. Score the untouched third point. Closely spaced anchors amplify coordinate errors. An oblique photograph may require a projective model, and bending requires a separately constrained model.

[Carnegie Mellon on transformation families](https://16385.courses.cs.cmu.edu/fall2020content/lectures/08_homographies/08_homographies_slides.pdf#page=18) · [Procrustes alignment](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.procrustes.html) can fit many points and permits reflection. [Lowe’s SIFT paper](https://www.cs.ubc.ca/~lowe/papers/ijcv04.pdf) addresses finding local correspondences. The example above assumes the two correspondences are already known.

### 2. Viewer, Viewed and View-site · T01, T03, T05

**Derived.** In [Gaucher’s framework](2026-11-29-owner-clarification-supplement.md), specify the camera pose, the mark, and the calibration and conditions. Write $y=F_s(v,o)$ for the predicted readout of viewer $v$ observing subject $o$ under conditions $s$. A useful viewpoint separates the candidate explanations within the error budget.

In the [two-depth example](../development/relational_reference_v01/two-views.md), a stationary mark could be at depth 10 or 20. Both positions initially project to horizontal pixel 480. For parallel calibrated views with horizontal translation $B$ and focal length $f=800$ pixels, the shift at depth $Z$ is $d=fB/Z$. The separation between predictions is

$$
D=800|B|\,|1/10-1/20|=40|B|.
$$

With a common hard error bound $\varepsilon$ on the **second coordinate**, compatible intervals are disjoint exactly when $D>2\varepsilon$. At ±5 pixels, the translation must **exceed 0.25 scene units**. At exactly 0.25 the predictions are 460 and 470. The reading 465 fits both. At one unit the predictions are 400 and 440. A reading of 420 then fits neither at ±5.

This assumes the first coordinate, poses and calibration are exact, the same mark is visible, and the direction is fixed. If both image readings can err by ±5, the error in their difference can reach ±10. A single error allowance cannot silently stand in for both. There is no universally best pose in this calculation.

[Cornell stereo geometry](https://www.cs.cornell.edu/courses/cs5670/2017sp/lectures/lec13_stereo.pdf#page=36) · [Original mathematical model](2026-11-29-relational-mathematics-v0.1.md)

### 3. Woven Matrix and interval logic · T10

**Proposed application.** For a fixed set of candidate locations $\Omega_0$, an observation $y_k$, a nonnegative tolerance $e_k$ and a declared prediction rule $F_k$, retain

$$
\Omega_k=\{x\in\Omega_{k-1}:|F_k(x)-y_k|\leq e_k\}.
$$

Adding a constraint can only remove possibilities. Intersecting $[2,6]$ with $[5,8]$ leaves $[5,6]$. Adding $[7,9]$ leaves nothing. Repeating an identical constraint adds no information. An empty intersection calls for checking the data, error bounds and candidate set. It gives no reason to choose the nearest candidate by default.

## Light and motion

### 4. Otter’s Light Box and reflected views

**Derived.** A mirror plane through $p$ with unit normal $n$ maps a point $x$ to

$$
x'=x-2n[n^\mathsf T(x-p)].
$$

The normal component changes sign and the parallel part stays fixed. Applying the same reflection twice returns $x$. A mirror at $x=2$ sends $(5,4)$ to $(-1,4)$ and back. This checks the transformation. It does not establish physical alignment, lens calibration or recognition performance.

[Higham on Householder reflections](https://nhigham.com/2020/09/15/what-is-a-householder-matrix/) · [Recorded software checks](../verification/2026-11-29-results.md)

### 5. Light and shadow

**Derived.** Put a point lamp at the origin, a screen at depth $D$ and an opaque edge at $(x,z)$ with $0<z<D$. Similar triangles predict the shadow coordinate

$$
x_s=D\,x/z.
$$

With $D=6$, edges at $(1,2)$ and $(2,4)$ both project to 3. Move the lamp sideways to $L=1$ at depth zero, keeping the screen fixed. Now $x_s=L+D(x-L)/z$, giving **1 and 2.5**. Changing the source position discriminates between geometries the first shadow could not separate.

An extended lamp introduces a penumbra. Brightness can also change without any edge moving. For an ideal diffuse surface with fixed albedo and a distant light of constant intensity, the angular factor is $\max(0,\cos\theta)$. At 60° it is one half. That is a separate prediction from shadow position.

[Ray–plane intersection](https://www.khoury.northeastern.edu/home/fell/CS4300/Lectures/CS4300F2012-26-RayPlane-Triangle-intersection.pdf#page=5) · [Cornell on diffuse shading](https://www.cs.cornell.edu/courses/cs4620/2017sp/slides/05rt-shading.pdf#page=8) · [Reconstruction proposal](2026-12-08-light-shadow-and-temporal-clarification.md)

### 6. Occurrence, recording and interpretation · T06

**Model.** Let $E$ mean an event occurred and $D$ mean a detector fired. If the event rate is $p$, sensitivity is $s$ and the false-positive rate is $f$, [Bayes’ theorem](https://online.stat.psu.edu/stat414/Lesson06) gives the fraction of detections associated with real events

$$
P(E\mid D)=\frac{sp}{sp+f(1-p)}
$$

when the denominator is positive. Suppose a machine stamps 10 of 1,000 labels. A scanner detects 9 of those and flags 99 clean labels. Only **9 of 108** flags are correct. A later reader can interpret that record without being present at the original stamping. The example separates three steps while leaving broader claims about observers and physical reality open.

### 7. In–Eight–Out

**Counterexample.** The [Gerono curve](https://mathworld.wolfram.com/EightCurve.html) can be written $r(t)=(\sin t,\sin t\cos t)$. Its position is $(0,0)$ at both $0$ and $\pi$. Its velocities are $(1,1)$ and $(-1,1)$. Identical positions can correspond to distinct states. A crossing alone tells us nothing about which branch connects to which. The [proposed U-shaped coupling](2026-12-08-light-shadow-and-temporal-clarification.md) needs independent connectivity and timing rules. A drawn loop supplies no evidence of circulating physical time.

## Patterns

### 8. Does a recurring 45° direction mean anything?

**Derived under a stated null model.** Freeze a reference direction before looking at the image. Let $\theta$ be uniform over a full circle. For a tolerance of $\delta$ degrees around the nearest multiple of 45°, with $0\leq\delta\leq22.5$,

$$
P(\text{hit})=\frac{2\delta}{45}.
$$

At ±5° the chance is **22.2%** for one draw. Over ten independent draws, the chance of at least one match reaches $1-(7/9)^{10}$, or **91.9%**. These are illustrative probabilities. Adjacent edges in a photograph are usually dependent. The actual image distribution and effective number of searches are unknown.

**Proposed diagnostic.** Use angles in radians. The magnitude $R_8$ measures shared spacing modulo 45°. The signed score $C_8$ measures alignment to the declared zero.

$$
m_8=\frac1N\sum_{j=1}^N e^{8i\theta_j}.
$$

Set $R_8=|m_8|$ and $C_8=\operatorname{Re}(m_8)$. Directions at 0°, 45°, 90° and 135° give $(R_8,C_8)=(1,1)$. Shift every direction by 22.5° and the result is **(1,−1)**. A high magnitude alone cannot identify the proposed orientation. Even a single repeated direction gives magnitude one. Report the occupied directions and compare with images preserving ordinary horizontal and vertical edges. Apply the same search budget to the controls.

[Mean resultant vectors](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.circmean.html) · [Recorded limits on the 45° claim](../verification/2026-11-29-prediction-audit.md)

### 9. Eagle–Cup-in-Hand, nesting and scale · T11, T12

**Derived.** For a regular smooth planar curve, a uniform enlargement by $s>0$ multiplies length by $s$ and divides unsigned curvature by $s$. The dimensionless product $\kappa L$ survives. Circles of radius 2 and 6 have curvatures $1/2$ and $1/6$. With $L$ the circumference, each gives $2\pi$. Many shapes can share a single summary, so compare corresponding points and hold out the parent outline.

A stricter candidate for a spiral is $r(\theta)=a e^{b\theta}$, with $a>0$. Equal angle steps imply a constant radius ratio $e^{b\Delta\theta}$. Radii 2, 3 and 4.5 at equal steps predict **6.75** at the next step. Equal radial increments instead fit 2, 3 and 4, predicting **5**. For the same starting radii 2 and 3, the two models already disagree at the third observation. Choose the centre, angle steps, allowed bending and comparison model before revealing the next arc. Neither toy sequence establishes a pattern in a natural object.

[Curvature](https://mathworld.wolfram.com/Curvature.html) · [Logarithmic spiral](https://mathworld.wolfram.com/LogarithmicSpiral.html) · [Archimedes’ spiral](https://mathworld.wolfram.com/ArchimedesSpiral.html)

### 10. Frequency-driven formation · T13

**Established comparison.** A uniform ideal string with fixed ends, length $L$ and wave speed $v$ admits modes

$$
f_n=\frac{nv}{2L},\qquad n=1,2,\ldots
$$

For $L=1$ metre and $v=100$ m/s, mode 2 has frequency 100 Hz. Halving the length yields that same frequency in mode 1. The first case has an interior node and the second has none. Conversely, doubling $v$ at fixed $L$ and $n$ doubles frequency while leaving the node positions unchanged.

Frequency alone cannot determine a unique pattern even in this simple system. A material-specific formation claim needs a mechanism, boundary conditions and a new spatial prediction that differs from a competing explanation. [Fixed-end normal modes, Texas A&M](https://sibor.physics.tamu.edu/wp-content/uploads/sites/15/2023/04/lecture12HASversion49.pdf#page=33)

## Prediction

### 11. Three-Curl and recursive triads · T07, T08

**Proposed comparison.** Vary three factors independently over levels $a,b,c\in\{-1,1\}$ and measure a response $y_{abc}$ at every combination. In a balanced, fully crossed design, the coefficient of the three-way term under this coding is

$$
\beta_{ABC}=\frac18\sum_{a,b,c}abc\,y_{abc}.
$$

For $y=a+b+c$, the coefficient vanishes. For $y=abc$, it equals one. This demonstrates how a joint dependence could be distinguished from additive terms. It gives no evidence of a quantum connection. A real test needs replication, equally informative alternatives and held-out prediction. A full three-way tree of depth $d$ has $3^d$ leaves. That count is a design choice and does not measure predictive value.

[NIST on factorial effects and interactions](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35i.htm) · [Evaluation on unseen observations](https://scikit-learn.org/stable/modules/cross_validation.html)

### 12. Can a visible vein predict a concealed continuation?

**Proposed test for DGAP-3D.** Before reveal, record a prediction $\hat p_i$, a straight-line baseline $b_i$ and a common physical coordinate frame. Once a custodian supplies the corresponding point $p_i$, score the paired reduction in miss distance

$$
g_i=\lVert b_i-p_i\rVert_2-\lVert\hat p_i-p_i\rVert_2.
$$

A baseline miss of 5 mm and a predicted miss of 2 mm give **+3 mm**. Reversing them gives **−3 mm**. These are invented distances. Specify how to handle branches, absent features, uncertainty and abstentions before inspection. Count independent specimens and report coverage alongside errors.

**Observed on a different task.** The [historical contour audit](../verification/2026-11-29-prediction-audit.md) recorded 19 of 100 withheld segment checks passing. **Zero of 20 ovals passed all five checks.** Those checks used previously selected contours in the same images. They cannot establish performance on a hidden physical surface or on the recursive parent task.

## Sources and scope

Blake Gaucher developed the terminology and research questions. ChatGPT assisted with the new derivations, examples, diagram, arithmetic checks and editing. The mathematics uses established methods. The new numerical examples and tests are dated to this note. The earlier camera and curve examples are credited above. This note makes no claim of priority for those methods. The external references describe comparison methods and do not imply endorsement.

The register leaves **String Curl Theory (T02)** without a recovered operational definition. **T14** reserves space for future source-backed work. No physical equation has been assigned to either. The [original wording](2026-11-29-original-wording.md), [previous verification](../verification/README.md) and [earlier negative results](../verification/2026-11-29-prediction-audit.md) remain available.

**A useful replication report** names the view, the permitted transformations, the prediction made before reveal, the alternative and the miss distance. [Share a public counterexample](https://github.com/blakegaucher/blakegaucher/issues) using fabricated or openly licensed material.
