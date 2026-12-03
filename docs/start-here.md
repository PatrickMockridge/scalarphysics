# Start here: how to read this site

## What this site is arguing

One question runs through four traditions: when a document or a theory invokes a
"scalar," does the mathematics leave room for a new physical effect, or does it
describe the two transverse polarizations of ordinary electromagnetism in a
different notation?

The site follows that question from Maxwell's equations to the current test
programme. It is one argument in four parts, not a collection of essays.

## The answer in one paragraph

Whittaker's two scalars are an exact rank-two representation of the two
transverse polarizations, not a third mode. The four objects that carry the name
"scalar" are classified by invariant content and mode count: a gauge potential
(no invariant content for a null wave), Whittaker's two scalars (rank-two
representation), a Proca longitudinal mode (mass gap), and an independent light
scalar (new field). The unifying object is the cavity response function: the
exact-to-lumped limit, the passive bound, and the KMS face are properties of
one linear response. The four traditions are parameter regimes or pole types of
it. This is a mathematical unification, not a shared measured field. Tesla's
engineering is real but is ordinary near-field, ground-return, and cavity
physics. Kozyrev's model is overdetermined and its primary effect is null. The
Stargate documents supply the corpus for a formal channel case; they do not
specify a measured mechanism. The traditions converge on a response problem and
a test programme, not on a shared field.

## The story in six dates

| Date | Event | What it unlocks |
|---|---|---|
| 1865 | Maxwell's field equations | The field theory is born inside a mechanical model; the model is disposable |
| 1884–1887 | Heaviside and Hertz recast the equations; Hertz detects waves | The four equations, transverse radiation, and the field-first reading |
| 1888–1919 | Tesla's motors, lectures, Colorado Springs, Wardenclyffe, "The True Wireless" | The engineering regime the scalar claims later inherit |
| 1903–1904 | Whittaker's two papers | The exact two-scalar representation, and the confusion it invites |
| 1958–1971 | Kozyrev's time-density papers | The pseudo-scalar \(c_2\) model and its internal contradictions |
| 1984–1995 | Bearden's paper, program plans, AIR evaluation, declassification | The Stargate corpus and the scalar-thought framing |

The full chronology is in [the timeline](study/timeline.md).

## The four parts

| Part | Question it answers | Start at |
|---|---|---|
| I. The premise | What do the equations actually permit? | [Foundations](maxwell/index.md), [the scalar sector](study/scalar-sector.md) |
| II. The claims in their time | What did Tesla, Kozyrev, and Stargate actually claim? | [The Tesla thread](maxwell/06-the-tesla-thread.md) |
| III. How the claims are tested | What would count for or against each claim? | [Ten claims](claims/index.md) |
| IV. Synthesis and open questions | What survives, and what is still missing? | [The convergence](convergence.md), [the generous case](study/generous-case.md), [the generous world](study/generous-world.md), [the holofractographic universe](study/holofractographic-universe.md) |

## Vocabulary, defined once

### Evidence tiers

| Tier | Meaning |
|---|---|
| `T0` | Primary artifact: patent, paper, CIA record. Says what the source says, not whether it is true. |
| `T1` | Established or replicated physics. |
| `T2` | Peer-reviewed single result. |
| `T3` | Preprint or conference result. |
| `T4` | Government or grey literature. |
| `T5` | Secondary or advocacy source. |
| `T6` | Anecdote or unsourced claim. |

### Claim status

| Status | Meaning |
|---|---|
| `established` | Replicated and accepted in the relevant field. |
| `supported` | Evidence favors it, with caveats. |
| `contested` | Serious evidence on both sides. |
| `unsupported` | The evidence does not support it, but does not rule it out. |
| `unsubstantiated` | Asserted without adequate evidence. |
| `no reliable evidence` | Tested; the evidence is absent or failed. |

The full rubric, including what would change a status, is in
[How claims are judged](claims/how-we-grade.md).

### Formal grades

| Grade | Meaning |
|---|---|
| `F` | Lean-checked, no `sorry`, exact axiom footprint, standard or source-arithmetic model. |
| `F-CANDIDATE` | Lean-checked and sorry-free, but the model is a reconstruction, toy, or extension. |
| `READING` | A definitional identity or convention, not a derivation. |
| `N` | A reproducible Python certificate only. |
| `NONE` | No formal result. |

The audit rules are repository-only:
[proof grading](https://github.com/PatrickMockridge/scalarphysics/blob/main/docs/formal/grading.md).
No formal grade changes an empirical status.

### Core terms

- **Cavity response:** the response function \(Z(\omega)\) of a linear cavity;
  its poles satisfy the exact-to-lumped Helmholtz condition, its passive face
  is contractive, and its thermal face is KMS. The Helmholtz resonator is its
  canonical lumped realization.
- **Scalar potential:** the time component of \(A^\mu\), gauge dependent, not an
  independent mode.
- **Whittaker's \(F,G\):** two Hertz scalars that generate the transverse field;
  a representation, not a third polarization.
- **Proca longitudinal mode:** the third polarization a massive vector would
  have; excluded in vacuum by the photon-mass bound.
- **Light scalar field:** a separate spin-0 field with its own coupling;
  constrained by experiment, not automatically "scalar radiation."
- **Gauge transformation:** \(A_\mu\to A_\mu+\partial_\mu\Lambda\); it changes
  the potentials, not the fields.
- **Near field:** reactive terms that fall faster than \(1/r\) and carry no net
  time-averaged power to infinity.
- **QLF:** the pinned Quantum Logical Framework, a Lean formal project used here
  as a T3 structural-elucidation source. It is not empirical evidence, has no
  Tesla, Kozyrev, or Stargate content, and its physical bridges are open.
- **Kautz sentence:** the uploader-attributed slogan that thoughts themselves are
  scalar waves; it names no field, coupling, or receiver.
- **Bearden paper:** the 1984 third-party scalar-weapon paper in the Stargate
  item; it supplies 90 of the item's 111 "scalar" occurrences.
- **Wardenclyffe premise:** the T6 assumption that Tesla's ground-coupled
  lighting worked at practical scale; a boundary condition for a model, not a
  measurement.

The [glossary](study/glossary.md) has the longer definitions.

## Where each decisive number lives

| Result | Canonical page |
|---|---|
| Proca bound and the 100 MHz exclusion | [Longitudinal modes and the Proca bound](maxwell/05-longitudinal-proca-bounds.md) |
| Schumann 10.6 Hz ideal versus 7.8 Hz observed | [The Tesla case](tesla/index.md), [Schumann lab](lab/schumann-cavity.md) |
| The `us-613809` archive correction | [The Tesla case](tesla/index.md#the-archive-correction) |
| Stargate 13/4/111/90 document counts | [The lineage page](maxwell/07-tesla-stargate-scalar-lineage.md), [the channel case](stargate/channel.md) |
| Kozyrev 700/2200/2.5 km/s and \(1/r\) versus \(1/r^2\) | [The Kozyrev case](kozyrev/index.md) |
| The four meanings of "scalar" | [Glossary](study/glossary.md#four-meanings-of-scalar), [the scalar sector](study/scalar-sector.md) |
| The Proca threshold and the two-mode bound | [The scalar-sector lab](lab/scalar-sector.md) |

Elsewhere these results are linked, not restated. A local number appears only
when it is doing local work.

## Four reading paths

1. **Linear:** Start here → Part I → Part II → Part III → Part IV. This is the
   intended order.
2. **Case-first:** [Tesla](maxwell/06-the-tesla-thread.md) →
   [Kozyrev](kozyrev/index.md) → [Stargate](stargate/channel.md) →
   [convergence](convergence.md).
3. **Evidence-first:** [ten claims](claims/index.md) →
   [experiments](experiments/index.md) → [formal proofs](formal/index.md) →
   [open questions](open-questions.md).
4. **Lab-first:** [the lab course](lab/index.md) →
   [Lab 01](lab/transverse-em-wave.md) →
   [Lab 06](lab/scalar-sector.md) →
   [Lab 13](lab/electrogravitic-utube.md) →
   [Lab 17](lab/convergence.md). The course follows the scalar question from
   the mode count to the record map, with the force question before the
   synthesis.

## What this site does not claim

It does not claim a scalar-wave detection, free energy, antigravity, or
successful remote viewing. It is not affiliated with the CIA, the former Project
Stargate program, the Tesla estate, or any claimant. See
[NOTICE.md](https://github.com/PatrickMockridge/scalarphysics/blob/main/NOTICE.md)
for source and licensing policy.
