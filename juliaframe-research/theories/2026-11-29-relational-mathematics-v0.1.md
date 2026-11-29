# JuliaFrame: three roles, one defined situation

**Research author:** Blake Gaucher  
**Affiliation:** Ancient Immortal Art | JuliaFrame  
**Mathematical exposition:** prepared with ChatGPT/Codex assistance  
**Version:** 0.1 · 29 November 2026 · release JF-2026-11-29-02

## Abstract

JuliaFrame organizes a situation through **Viewer, Viewed, and View-site**. This note gives those three roles a task-dependent mathematical interpretation. An application can specify an observation, a narrative perspective or a geometric instruction while retaining the same three names. We give explicit coordinate examples, identify invariants and counterexamples, and provide a runnable reference suite. The result is an operational formalization with synthetic verification. Its empirical advantage, universal minimality and physical hypotheses remain open.

The framework was [publicly documented in the earlier release](https://github.com/blakegaucher/blakegaucher/tree/a385d4d1fa6fa126d77496103a0cd6dfa2563f1a/juliaframe-research). **The notation and examples in this note were developed on November 29, 2026.** They are not represented as recovered 2025 equations. Standard mathematical constructions remain prior mathematics; the contribution claimed here is their explicit organization around Blake's three roles and the resulting testable specification.

## 1. Foundation and meaning

**Define the Viewer, the Viewed, and the View-site, then develop the application.**

| Role | Working definition | Examples |
| --- | --- | --- |
| Viewer | The selected observing, interpreting or acting reference. Consciousness is not a requirement of the formal role. | Person, chosen fictional character, camera pose, tool/controller reference. |
| Viewed | The subject or target relative to that reference. | Scene, narrative event, source landmark, workpiece target. |
| View-site | The context in which that reference and target are related, including the task's applicable conventions. | Story setting, calibrated viewing conditions, work coordinate frame and units. |

These are relational boundaries: each names the scope of a role. They need not be disjoint regions or different physical objects. A person can view their own reflection. Machine use assigns a functional reference role; it does not require a machine to perceive like a person.

**Observe → Resonate → Map → Reflect** remains Julia's operational methodology. It does not replace these roles. Optional application detail does not create nine, 27 or 81 mandatory fundamentals.

## 2. A declared mathematical schema

Let $\mathcal V$, $\mathcal O$ and $\mathcal S$ be the allowed descriptions of Viewer, Viewed and View-site. A situation is recorded as the ordered triple

$$
\tau=(v,o,s)\in\mathcal A\subseteq\mathcal V\times\mathcal O\times\mathcal S,
$$

where $\mathcal A$ contains the combinations allowed for the chosen application. A task supplies a possibly partial readout

$$
y=F_s(v,o).
$$

Here $F_s$ is the rule specified within the application context $s$; it is not a fourth fundamental role. A partial readout may remain undefined when required calibration, interpretation rules or data are absent.

For an observation, $y$ could be an image coordinate. For a geometric instruction, it could be a displacement. For a story, it may be a textual reading rather than a number. The common notation does not assert that these applications share one physical mechanism.

**Completeness is task-relative.** An application record is operationally complete for a requested output when its values and assumptions determine that output to the declared tolerance. Merely filling three headings does not establish this.

## 3. Unknown until the situation unfolds

A role can be defined before its particular occupant or value is known. Represent current possibilities by a nonempty candidate set $\Omega_t\subseteq\mathcal A$. Given data $d$ and a declared compatibility condition $C$, update it by

$$
\Omega_{t+1}=\{\tau\in\Omega_t:C(\tau,d)=1\}.
$$

Consequently,

$$
\Omega_{t+1}\subseteq\Omega_t.
$$

This elementary set inclusion says a fixed constraint filters possibilities. It does not guarantee that the retained possibilities contain the truth, that the data are reliable, or that one possibility remains. An empty set records incompatible constraints. Corrections to the candidate model require an explicit revision, rather than pretending the old set always contained the answer.

This is an **epistemic** description of incomplete information. No quantum measurement rule or claim that observation creates a physical event follows from it.

## 4. Geometric example: perspective

Use a distortion-free pinhole model. Assign:

- Viewer $v=(R,c)$: camera centre $c\in\mathbb R^3$ and a proper world-to-camera rotation $R\in SO(3)$.
- Viewed $o=X$: a scene point $X\in\mathbb R^3$.
- View-site $s=K$: calibration and pixel conventions, with focal lengths $f_x,f_y>0$ and principal point $(c_x,c_y)$.

Set $q=R(X-c)$ and require forward depth $q_z>0$. Then

$$
F_K(v,X)=
\left(f_x\frac{q_x}{q_z}+c_x,\;
      f_y\frac{q_y}{q_z}+c_y\right).
$$

This is standard projective geometry, organized here by the three roles. [OpenCV's official calibration documentation](https://docs.opencv.org/4.13.0/d9/d0c/group__calib3d.html) supplies the established camera model. Its extrinsic translation convention $t=-Rc$ is equivalent to the camera-centre convention used here.

### Coordinate consistency

Re-express the same physical scene using $X'=QX+b$, $c'=Qc+b$ and $R'=RQ^\mathsf T$, where $Q$ is a proper rotation and $b$ a translation. Then

$$
R'(X'-c')=RQ^\mathsf TQ(X-c)=R(X-c).
$$

The predicted image coordinate is unchanged. This follows from the assumptions and standard matrix algebra. It is not a new physical invariance law. Moving the camera alone generally changes the output; changing coordinate labels for everything consistently does not.

### Analytic fixture

For $c=0$, $R=I$, $X=(2,4,10)$ and $(f_x,f_y,c_x,c_y)=(800,600,320,240)$, the predicted pixel is $(480,480)$. Shifting the viewer to $c=(1,0,0)$ changes it to $(400,480)$. Doubling $f_x$ alone changes it to $(640,480)$.

### Depth counterexample

With $c=0$ and the same calibration and rotation, $(2,4,10)$ and $(4,8,20)$ both project to $(480,480)$. Thus a defined triad and one image point do not uniquely recover physical depth, a hidden surface or a unique object identity.

**November 29 reader’s note.** The ideal formula above uses $q_z>0$. The published Python example also rejects $q_z\leq 10^{-12}$ in scene units as a numerical guard. The worked depths are 10 and 20. For the result of moving the viewer and allowing measurement error, see the [executable two-view example](../development/relational_reference_v01/two-views.md).

## 5. Geometric example: CNC context

For an offline positioning calculation, assign the current tool reference $p_v$ to Viewer and the target $p_o$ in work coordinates to Viewed. View-site specifies work rotation $Q_s$, work origin $b_s$ and unit conversion $\alpha_s>0$ into millimetres. Then

$$
\Delta p=Q_s(\alpha_s p_o)+b_s-p_v.
$$

The output is a displacement in the machine frame. Coordinates and calibration are application details within the three roles. [LinuxCNC's official coordinate documentation](https://linuxcnc.org/docs/stable/html/gcode/coordinates.html) distinguishes machine and work coordinates; this small example is not a controller implementation.

For $Q_s$ a $90^\circ$ rotation around $z$, $b_s=(100,200,0)$ mm, $p_o=(10,0,5)$ mm and $p_v=(90,200,5)$ mm, $\Delta p=(10,10,0)$ mm. A one-inch target with $\alpha_s=25.4$ agrees with a 25.4-mm target with $\alpha_s=1$.

These are numeric geometry examples only. They issue no motion commands and omit machining dynamics, clearance, feeds, compensation and machine-specific execution rules. The schema frames that work; an actual application must specify the required details.

## 6. What minimality means here

For the deliberately chosen scalar task

$$
F_s(v,o)=s(o-v),
$$

each role can matter. With $o=1,s=1$, varying $v\in\{0,1\}$ yields outputs $\{1,0\}$. Analogous omissions of $o$ or $s$ also leave ambiguous outputs in the supplied fixtures.

This establishes dependence within that declared task. It does not prove that every task requires three independently varying inputs. A constant readout is an immediate counterexample to that stronger claim. A triple can also be encoded as a single record; field count alone is not a proof of universal necessity or unique architecture.

The public foundation remains three named roles. Claims that they are necessary and sufficient to define all physical reality remain philosophical or scientific propositions awaiting further specification and discriminating evidence.

## 7. Verification and open empirical question

The [public reference examples](../development/relational_reference_v01/README.md) include analytic fixtures, consistent frame changes, invalid inputs, unit conversions, missing-role ambiguity and explicit counterexamples. The accompanying report separates those checks from the standard quantum contrast, existing Light Box tests and physical validation.

A useful future empirical question is whether three-role records improve accurate reconstruction of a task over equally informative comparison records. Freeze task families, instructions, outputs, time budgets, exclusions and scoring before testing. Include unfamiliar tasks and independent reviewers. No such performance advantage is reported in this release.

## Authorship and evidence

Blake supplied the framework, terminology, intended simplicity and cross-domain examples. ChatGPT/Codex drafted this notation, code, derivations and test design on November 29, 2026. The historical conception record and its missing original-export authentication remain as stated in the first release. No detailed anchor, private source image or sealed answer is needed to reproduce the new generic reference examples.

## Collaboration

Blake Gaucher welcomes written proposals for independent review, reproducible tests and funded or paid research around a precisely scoped task. Use the [public repository](https://github.com/blakegaucher/blakegaucher/issues) to describe the question, materials, deliverable and resources. Detailed anchors and private experimental targets require an agreed disclosure scope.

