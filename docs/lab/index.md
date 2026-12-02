# Interactive lab: Maxwell to scalar physics

This lab turns the derivation chain in [Maxwell to scalar physics](../maxwell/index.md)
into browser toys. Each page isolates one idea, exposes a few parameters, and
labels the result for what it is: a **toy model, not a measurement**.

No new claim IDs are introduced. The demos link the existing dossiers for
[`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition),
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum), and
[`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian).

!!! warning "Toy models, not measurements"
    These canvases are schematics. They do not measure a field, fit data, or
    detect a scalar or longitudinal mode. The Python simulations and the
    static figures remain the reproducible reference.

## The five demonstrations

| Demo | What it shows |
|---|---|
| [Transverse EM wave](transverse-em-wave.md) | Animated E and cB sine curves for a vacuum plane wave; vary wavelength and amplitude. |
| [Gauge invariance](gauge-invariance.md) | Two potential representatives, one physical field; potentials change, E and B do not. |
| [Whittaker TE/TM](te-tm-decomposition.md) | Rotate a plane wave and split it into the F (TM) and G (TE) Hertz sectors. |
| [Proca longitudinal mode](proca-longitudinal.md) | Explore the massive-vector weight and the required photon mass against the PDG bound. |
| [Near/far dipole](near-far-dipole.md) | Animate a dipole cross-section and separate the reactive near field from the radiating field. |

## Four meanings of "scalar"

The word does a lot of work in scalar-wave claims. The lab keeps these four
objects separate:

| Usage | What it is | Independent mode? |
|---|---|---|
| Scalar potential \(\phi\) | Time component of \(A^\mu\); gauge dependent | No |
| Whittaker's \(F,G\) | Hertz scalars generating the transverse field | No; a representation |
| Proca longitudinal mode | Third polarization of a massive vector | Yes, if \(m_\gamma\neq0\) |
| Light scalar field | Separate spin-0 field with its own coupling | Yes, as a different field |

The first two describe the same two transverse polarizations. The last two are
genuine additional degrees of freedom, but they require a mass term or a new
field and are constrained by experiment.

## How to read a lab demo

- **Controls:** every parameter is a native range or checkbox; nothing requires
  pointer dragging.
- **Text summary:** open “Text summary and current values” under a canvas to
  read the numbers without the animation.
- **Reduced motion:** if your system requests reduced motion, the animation
  starts paused. “Step phase” still advances one frame.
- **Static fallback:** the matching PNG and derivation page remain available;
  the lab is progressive enhancement, not the evidence.

## What the lab does not claim

- No scalar-wave detection, no free energy, no antigravity, no remote viewing.
- No claim that a gauge-dependent potential is a physical signal.
- No claim that Whittaker's \(F,G\) add a third mode.
- No claim that a Proca model weight is a measured amplitude.

Continue with the derivation pages, or start with the
[transverse wave](transverse-em-wave.md).
