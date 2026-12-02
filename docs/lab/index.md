# Interactive lab: twelve windows into the argument

The lab turns the derivation chain and the case files into browser models. Each
page isolates one idea, exposes a few parameters, and says what the static
figure cannot show.

!!! warning "Toy models, not measurements"
    These canvases are schematics. They do not measure a field, fit data, or
    detect a scalar or longitudinal mode. The Python simulations and the static
    figures remain the reproducible reference.

The central distinction is the one from [the glossary](../study/glossary.md#four-meanings-of-scalar):
a scalar potential or Whittaker scalar is a representation of the two
transverse modes, not a third force. The lab keeps that distinction visible.
For why the same equations support several regimes, see
[the framework page](../maxwell/00-maxwell-as-a-framework.md).

## The demos, by part

### Part I: the premise

| Demo | What it shows |
|---|---|
| [Transverse EM wave](transverse-em-wave.md) | A fixed window where wavelength visibly changes the crest count, with E and cB in phase. |
| [Gauge invariance](gauge-invariance.md) | Two potential representatives, one physical field; the field panel stays invariant as the gauge dial moves. |
| [Whittaker TE/TM](te-tm-decomposition.md) | The F (TM) and G (TE) Hertz sectors of a plane wave, with live power fractions. |
| [Proca longitudinal mode](proca-longitudinal.md) | The massive-vector weight and the photon-mass bound. |
| [Near/far dipole](near-far-dipole.md) | The \(1/r^3\), \(1/r^2\), and \(1/r\) regimes and the radiating field. |

### Part II: the claims in their time

| Demo | What it shows |
|---|---|
| [Tesla resonator](tesla-resonator.md) | Coupled LC tanks exchanging energy; efficiency versus coupling and Q. No gain. |
| [Schumann cavity](schumann-cavity.md) | Earth-ionosphere standing modes; the ideal 10.6 Hz and observed 7.8 Hz fundamental. |
| [Kozyrev consistency](kozyrev-consistency.md) | The \(c_2\) arithmetic, the 1 AU delay, the \(1/r\) versus \(1/r^2\) conflict, and frame dragging. |
| [Stargate evidence](stargate-evidence.md) | The resolution ladder, the documentary/physical Bayes factors, and the zero-coupling channel. |

### Part III: how the claims are tested

| Demo | What it shows |
|---|---|
| [Detection SNR](detection-snr.md) | Matched-filter sensitivity, threshold, and the \(1/\sqrt{T}\) improvement. |

### Part IV: synthesis and open questions

| Demo | What it shows |
|---|---|
| [The convergence](convergence.md) | Four warrants feeding one claimed channel; toggling them changes the warrant count, never the mode count. |
| [Thread integration](thread-integration.md) | Three conventional near-tower paths; ground return reaches a lighting threshold with the scalar sectors at zero, and the matching efficiency is bounded by one. |

## How to read a demo

- **Controls:** every parameter is a native range, checkbox, or button; nothing
  requires pointer dragging.
- **Text summary:** open “Text summary and current values” under a canvas to
  read the numbers without the animation.
- **Reduced motion:** if your system requests reduced motion, the animation
  starts paused. “Step” advances one frame.
- **Static fallback:** each page links the matching PNG or derivation, so the
  argument does not depend on JavaScript.

## What this unlocks

The demos make the models visible, not measured. The synthesis that places them
together is [the convergence](../convergence.md); the problems none of them
closes are in [the open questions](../open-questions.md). For the derivation
chain itself, start at [the premise](../maxwell/index.md).
