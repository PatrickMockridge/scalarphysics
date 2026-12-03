# The lab: interactive models and computational reports

The lab collects two kinds of page. The browser models isolate one equation and
let you move a parameter. The computational reports state a theorem, a
certificate residual, or a numerical convergence and give the command that
reproduces it.

!!! warning "Models and reports, not measurements"
    The browser canvases are schematics. The computational reports are
    certificates and numerical checks. None of them measures a field, fits a
    detection, or establishes a scalar or longitudinal mode. The Python
    simulations and the static figures remain the reproducible reference.

The central distinction is the one from
[the scalar sector](../study/scalar-sector.md) and
[the glossary](../study/glossary.md#four-meanings-of-scalar): a gauge potential
has no invariant content for a null wave, a Whittaker scalar is a rank-two
representation, a Proca longitudinal mode has a mass gap, and a light scalar is
a separate field. The lab keeps that classification visible. For why the same
equations support several regimes, see
[the framework page](../maxwell/00-maxwell-as-a-framework.md).

## The pages, by part

### Part I: the premise

| Page | What it shows |
|---|---|
| [Transverse EM wave](transverse-em-wave.md) | A fixed window where wavelength visibly changes the crest count, with E and cB in phase. |
| [Gauge invariance](gauge-invariance.md) | Two potential representatives, one physical field; the field panel stays invariant as the gauge dial moves. |
| [Whittaker TE/TM](te-tm-decomposition.md) | The F (TM) and G (TE) Hertz sectors of a plane wave, with live power fractions. |
| [Proca longitudinal mode](proca-longitudinal.md) | The massive-vector weight and the photon-mass bound. |
| [Near/far dipole](near-far-dipole.md) | The \(1/r^3\), \(1/r^2\), and \(1/r\) regimes and the radiating field. |
| [Scalar-sector classification](scalar-sector.md) | The four scalar objects, the null-wave invariants, the Whittaker rank diagnostic, the Proca weight and PDG threshold, and the two-mode bound. |
| [Cavity response](helmholtz-response.md) | The exact-to-lumped pole, the massive shift, the passive reflection bound, the KMS detailed-balance ratio, and the pole classification. |
| [Helmholtz convergence](helmholtz-limit.md) | The exact duct-cavity condition, the lumped limit, the scalar realization, and the massive-scalar shift. |

### Part II: the claims in their time

| Page | What it shows |
|---|---|
| [Tesla resonator](tesla-resonator.md) | Coupled LC tanks exchanging energy; efficiency versus coupling and Q. No gain. |
| [Schumann cavity](schumann-cavity.md) | Earth-ionosphere standing modes; the ideal 10.6 Hz and observed 7.8 Hz fundamental. |
| [Kozyrev consistency](kozyrev-consistency.md) | The \(c_2\) arithmetic, the 1 AU delay, the \(1/r\) versus \(1/r^2\) conflict, and frame dragging. |

### Part III: how the claims are tested

| Page | What it shows |
|---|---|
| [Detection SNR](detection-snr.md) | Matched-filter sensitivity, threshold, and the \(1/\sqrt{T}\) improvement. |

### Part IV: synthesis and open questions

| Page | What it shows |
|---|---|
| [The convergence](convergence.md) | Certificate residuals, the four-record map, conditional mode counts, and the Helmholtz table. No canvas. |
| [Holofractal identities](holofractal-identities.md) | PSU counts, the proton-radius near-hit, the critical-density identity, the entropy ratio, and the proton clock. No canvas. |
| [Horizon thermodynamics](horizon-thermodynamics.md) | The horizon object, the exact H1-H4/H7 chain, the proton and Hubble numbers, and the QLF normalization comparison. No canvas. |
| [Earth-return model](thread-integration.md) | The quasi-static, inductive, and radiated boundary-value expressions, their validity edges, and the matching efficiency. No canvas. |

## How to read a lab page

- **Interactive pages:** every parameter is a native range, checkbox, or button;
  nothing requires pointer dragging. Open “Text summary and current values” to
  read the numbers without the animation.
- **Reduced motion:** if your system requests reduced motion, the animation
  starts paused. “Step” advances one frame.
- **Computational reports:** the tables and residuals are deterministic. Each
  page gives the Python command and the source link.
- **Static fallback:** each page links the matching PNG or derivation, so the
  argument does not depend on JavaScript.

## What this unlocks

The pages make the models visible, not measured. The synthesis that places them
together is [the convergence](../convergence.md); the problems none of them
closes are in [the open questions](../open-questions.md). For the derivation
chain itself, start at [the premise](../maxwell/index.md).
