# The lab: a guided course in what a scalar can do

**Status of this course:** browser models and computational reports, not
measurements. Each displayed number is parity-tested against the Python
simulation where a simulation exists; the static figures are the reproducible
reference. The course is a way through the argument.

## The question

When a document or a theory invokes a "scalar," does the mathematics leave room
for a new physical effect, or does it describe the two transverse polarizations
of ordinary electromagnetism in a different notation? The course answers that
question in five acts: the mode count, the scalar map, the records, the thermal
face, and the synthesis. Act III closes with the complementary force question:
a conventional actuator, a coupling target, and the test that would revise the
claim.

## What you will be able to do

- Count the modes a field carries, and say what a third mode would cost.
- Distinguish the four vacuum objects that carry the name "scalar," and the
  medium mode that is not a vacuum mode.
- Read the cavity response: its poles, its passive bound, and its thermal face.
- Place Tesla, Schumann, Kozyrev, and Stargate as regimes or pole types of one
  response.
- State what would move each claim and what remains open.
- State what a new force would have to do to survive the null tests.

## How the course works

Predict, observe, explain, connect. Each lab has a question, a prediction, a
model, a check with a collapsible answer, a positive takeaway, a scope note, and
a next link. Interactive labs have sliders and a canvas; computational labs have
tables, figures, and a reproduce command. Do them in order; the argument builds.

## The route

| Act | Lab | Question | What it establishes | Claim or record |
|---|---|---|---|---|
| I | [01 Two polarizations](transverse-em-wave.md) (interactive) | How many modes does light carry? | Two transverse modes; the baseline | `whittaker-decomposition` |
| I | [02 Gauge is not a mode](gauge-invariance.md) (interactive) | Does a gauge choice create a mode? | Potentials change; fields do not | `whittaker-decomposition` |
| I | [03 Whittaker's two scalars](te-tm-decomposition.md) (interactive) | Representation or third mode? | Rank two; no third mode | `whittaker-decomposition` |
| I | [04 The Proca cost](proca-longitudinal.md) (interactive) | What would a third mode require? | A mass above the photon-mass bound | `longitudinal-vacuum` |
| I | [05 Near field](near-far-dipole.md) (interactive) | Is the near field a longitudinal mode? | Reactive; only the \(1/r\) term radiates | `tesla-non-hertzian` |
| II | [06 The scalar map](scalar-sector.md) (report) | Which object called "scalar" is which? | Four vacuum objects plus a medium mode | `helmholtz-scalar-cavity` |
| II | [07 The cavity response](helmholtz-response.md) (report) | What does a scalar cavity do? | Poles, passive bound, KMS face | `helmholtz-scalar-cavity` |
| II | [08 Exact to lumped](helmholtz-limit.md) (report) | How good is the approximation? | First-order error; controlled | `helmholtz-scalar-cavity` |
| III | [09 Two-mode transfer](tesla-resonator.md) (interactive) | How much power can two modes carry? | Bounded efficiency; critical coupling | `tesla-non-hertzian` |
| III | [10 The Schumann cavity](schumann-cavity.md) (interactive) | A resonance or a power channel? | A real cavity mode, not a scalar channel | `tesla-non-hertzian` |
| III | [11 The earth-return anchor](thread-integration.md) (report) | Does the model close the claim? | A consistency check, not a measurement | `tesla-non-hertzian` |
| III | [12 A null test](detection-snr.md) (interactive) | What can sensitivity exclude? | The bound, and the \(1/\sqrt{T}\) gain | `longitudinal-vacuum` |
| III | [13 The electrogravitic question](electrogravitic-utube.md) (report) | Where would a new force fit? | A conventional actuator and a coupling target | `electrogravitics` (provisional) |
| IV | [14 Kozyrev's arithmetic](kozyrev-consistency.md) (interactive) | Why does the 1958 model fail? | Overdetermined; the steelman is parity-odd | `kozyrev-causal-mechanics` |
| IV | [15 Horizon identities](holofractal-identities.md) (report) | What is exact, what is empirical? | Exact algebra; one empirical near-hit | Haramein/PSU record |
| IV | [16 Horizon thermodynamics](horizon-thermodynamics.md) (report) | Is the thermal face a theorem? | Model identification; A3 would make it a theorem | `helmholtz-scalar-cavity` |
| V | [17 The convergence](convergence.md) (report) | What does the whole argument look like? | Records as regimes of one response | The record map |

## What the labs are and are not

!!! warning "Models and reports, not measurements"
    The canvases are browser schematics. The computational pages report
    symbolic certificates and numerical checks. None of them measures a field,
    fits a detection, or establishes a scalar or longitudinal mode. The Python
    simulations and the static figures remain the reproducible reference.

The open bridges and the upgrade conditions are on
[the generous case](../study/generous-case.md); the claim statuses are in
[the claim taxonomy](../claims/taxonomy.md). The lab teaches the models; it does
not move a status. The electrogravitic lab is a computational report; it does
not move the claim status.

## Start

[Lab 01 — Two polarizations: how many modes does light carry?](transverse-em-wave.md)
