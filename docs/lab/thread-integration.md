# Lab 11 — The earth-return anchor: does the model close the claim?

**Claim:** [`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian) · **Status:** engineering core supported; scalar interpretation unsupported · **Type:** computational report · **What this lab tests:** the boundary-value model and its validity domains.
{: .lab-meta }

## The question

Tesla's earth-return reading is a boundary-value proposal: a hemispherical
electrode injects current into a conducting half-space, and a buried receiver
sees the radial voltage gradient. Does the conventional model close the
Wardenclyffe anchor? This lab evaluates the ground, inductive, and radiated
paths at the documented scale and checks their validity domains.

## Predict

Before reading the table: which path's threshold crossing is inside its stated
validity domain? Is the far-field formula valid at 1 m?

## The model

### The model

A hemispherical electrode injects current \(I\) into a uniform half-space of
resistivity \(\rho\). A receiving electrode of separation \(d\), normal to the
radial field, sees

\[
V_g(r)=\frac{\rho I d\cos\theta}{2\pi r^2}.
\]

The quasi-static ground model is valid for

\[
a\ll r\ll\delta,
\qquad
\delta=\sqrt{\frac{2\rho}{\omega\mu_0}}.
\]

Two conventional alternatives are the inductive near field of small loops and
the far field of short dipoles:

\[
V_i(r)=\frac{\mu_0\omega I A_tA_r}{2\pi r^3},
\qquad
V_{\rm rad}(r)=\frac{\eta_0 I L_tL_r}{2\lambda r}.
\]

The inductive expression is valid for \(r\ll\lambda\). The radiated expression
is valid only for \(r\gg\lambda\); its algebraic threshold can lie outside its
own domain.

The two-mode matching efficiency is a separate bounded quantity:

\[
\eta(\kappa)=\frac{4\kappa^2}{(1+\kappa^2)^2},
\qquad 0\le\eta\le1.
\]

It peaks at one at \(\kappa=1\), and

\[
1-\eta(\kappa)=\frac{(\kappa^2-1)^2}{(1+\kappa^2)^2}.
\]

It is not the passive efficiency \(1/(1+\kappa)\), and neither expression is a
scalar-channel gain. The theorem is C5 on
[the scalar sector](../study/scalar-sector.md); the Lean anchor is
`ScalarPhysics.Integration.TeslaTransfer.two_mode_efficiency_le_one`. A scalar
channel would need a third port, active gain, or a non-Maxwell field equation.

### Default evaluation

The defaults are \(\rho=100\ \Omega\cdot\mathrm{m}\), \(I=10\) A,
\(f=100\) kHz, \(d=1\) m, \(A_t=A_r=10\) m\(^2\), \(L_t=L_r=10\) m, and a
100 V threshold.

| Quantity | Value |
|---|---|
| Skin depth \(\delta\) | 15.92 m |
| Wavelength \(\lambda\) | 2997.92 m |
| Near-field edge \(\lambda/(2\pi)\) | 477.13 m |
| Ground voltage at 1 m | 159.15 V |
| Inductive voltage at 1 m | 125.66 V |
| Radiated voltage at 1 m | 62.83 V |
| Ground threshold distance | 1.262 m |
| Inductive threshold distance | 1.079 m |
| Radiated threshold distance | 0.628 m |
| Ground threshold inside its domain | yes |
| Inductive threshold inside its domain | yes |
| Radiated threshold inside its domain | no |

The ground and inductive threshold crossings are inside their stated validity
domains. The radiated crossing is not: 0.628 m is far below the 2998 m
wavelength, so the far-field formula cannot be used there. That is a validity
failure, not a measurement.

### Sector count at the same parameters

| Record | Assignment | New modes |
|---|---|---|
| Whittaker | Maxwell representation | 0 |
| Tesla | Maxwell boundary-value application | 0 |
| Stargate | channel case, not a block | 0 |
| Kozyrev | conditional \(\chi\) block | 1 |

The scalar sectors can be added to the ansatz, but they do not change the
conventional \(V_g\), \(V_i\), or \(V_{\rm rad}\) curves. Adding a sector is an
addition, not a substitute for the ground-return path.

## What you are seeing

The ground and inductive paths have threshold crossings inside their domains.
The radiated path does not: its algebraic crossing sits in a region where the
far-field approximation is invalid. The table is a consistency check on the
conventional paths, not a measurement of a scalar channel. The sector count is
separate: the scalar blocks add modes only if their fields exist.

![Earth-return paths and their validity domains](../figures/thread_integration.png#only-light)
![Earth-return paths and their validity domains (dark)](../figures/thread_integration-dark.png#only-dark)

*The ground, inductive, and radiated voltage paths at the documented scale.
Model output, not a measurement.*

## Check

!!! question "Check"
    The radiated formula gives a threshold distance, but the table flags it
    outside its domain. Why is that a validity failure and not a measurement?

??? note "Answer"
    The algebraic crossing lies at \(r\ll\lambda\), where the far-field
    approximation is invalid. Using the formula there is extrapolation, not a
    detection. The ground and inductive crossings are inside their domains; the
    radiated one is not.

## What this establishes

The conventional ground and inductive paths cover their domains. A scalar
channel is an addition to the model, not a substitute for the ground-return
path. The earth-return model is a boundary-value consistency check, not a
measurement, and it does not establish long-distance wireless power. The full
model is on [the convergence page](../convergence.md#the-wardenclyffe-premise-and-the-scaled-tesla-anchor).

## Reproduce

```bash
uv run python -m sims.thread_integration --quick
uv run pytest -q tests/test_sims_thread_integration.py
```

The source is
[`sims/thread_integration.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/thread_integration.py).

## What it does not show

!!! warning "Model, not measurement"
    This page evaluates standard quasi-static, inductive, and far-field
    expressions at the documented Tesla scale. It is not a measurement of a
    scalar channel and does not establish Tesla's long-distance power claim.

The page has no measurement of a scalar field, no demonstration of long-distance
wireless power, and no claim that the ground-return premise is documented for
the tower lamps. It does not change any claim status.

## References

- [The convergence](../convergence.md)
- [The Wardenclyffe premise](../convergence.md#the-wardenclyffe-premise-and-the-scaled-tesla-anchor)
- [The Tesla case](../tesla/index.md)
- [Scalar hypotheses](../formal/scalar-hypotheses.md)
- [Simulation review](../figures/simulations.md)

**Previous:** [Lab 10 — The Schumann cavity](schumann-cavity.md) · **Next:** [Lab 12 — A null test](detection-snr.md)
{: .lab-next }
