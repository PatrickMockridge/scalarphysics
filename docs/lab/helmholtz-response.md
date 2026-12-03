# Lab 07 — The cavity response: what does a scalar cavity do?

**Claim:** [`helmholtz-scalar-cavity`](../claims/taxonomy.md#helmholtz-scalar-cavity) ·
**Status:** established mathematics; physical bridge open ·
**Type:** computational report ·
**What this lab tests:** the pole condition, the passive bound, and the KMS
face.
{: .lab-meta }

## The question

If a scalar field is a real field rather than a notation, it has a response. The
response function \(Z(\omega)\) is the organizing object of the argument: its
poles give the spectrum, its contractivity gives the passive bound, and its
detailed balance gives the thermal face. This lab reads all three faces from one
model.

## Predict

Before reading the tables: if the cavity is passive, can the reflected power
exceed the incident power? Where would you expect the two-mode efficiency to
peak, at weak coupling or at critical coupling?

## The model

A linear field \(u\) with \((\Box-\mu^2)u=0\) in a cavity of volume \(V\) with
Neumann walls, a neck of length \(L\) and area \(S\), a Dirichlet aperture, and a
lumped compliance \(C=V/(\rho c^2)\) has the response
\(Z=Z_{\rm neck}+Z_{\rm cav}\). Its poles satisfy

\[
\kappa L\tan(\kappa L)=\alpha,
\qquad
\kappa^2=\frac{\omega^2}{c^2}-\mu^2,
\qquad
\alpha=\frac{SL}{V}.
\]

The lumped pole and the relative shift are

\[
\omega_0^2=c^2\mu^2+\frac{c^2S}{LV},
\qquad
\frac{\omega}{\omega_0}-1
=-\frac{\alpha}{6}\frac{\alpha}{\mu^2L^2+\alpha}+O(\alpha^2).
\]

### Exact-to-lumped convergence

| \(\alpha\) | Exact \(x\) | Lumped \(x\) | Relative error |
|---:|---:|---:|---:|
| \(1.0\times10^{-4}\) | 0.010000 | 0.010000 | \(-1.667\times10^{-5}\) |
| \(3.0\times10^{-4}\) | 0.017320 | 0.017321 | \(-5.000\times10^{-5}\) |
| \(1.0\times10^{-3}\) | 0.031618 | 0.031623 | \(-1.666\times10^{-4}\) |
| \(3.0\times10^{-3}\) | 0.054745 | 0.054772 | \(-4.997\times10^{-4}\) |
| \(1.0\times10^{-2}\) | 0.099834 | 0.100000 | \(-1.664\times10^{-3}\) |
| \(3.0\times10^{-2}\) | 0.172344 | 0.173205 | \(-4.973\times10^{-3}\) |

The leading ratio is \(-1/6\). The convergence is first order in \(\alpha\),
not second order.

### Massive-scalar suppression

At \(\alpha=10^{-2}\), with \(\beta=\mu L\):

| \(\beta\) | Relative error | Predicted correction |
|---:|---:|---:|
| 0.0 | \(-1.664\times10^{-3}\) | \(-1.667\times10^{-3}\) |
| 0.5 | \(-6.393\times10^{-5}\) | \(-6.410\times10^{-5}\) |
| 1.0 | \(-1.646\times10^{-5}\) | \(-1.650\times10^{-5}\) |
| 2.0 | \(-4.145\times10^{-6}\) | \(-4.156\times10^{-6}\) |
| 5.0 | \(-6.646\times10^{-7}\) | \(-6.664\times10^{-7}\) |
| 10.0 | \(-1.662\times10^{-7}\) | \(-1.667\times10^{-7}\) |

The mass shifts the leading frequency and suppresses the finite-length
correction by \(\alpha/(\beta^2+\alpha)\).

### Passive bound

| \(\kappa\) | \(\eta\) | \(1-\eta\) | Passive fraction |
|---:|---:|---:|---:|
| 0.00 | 0.000 | 1.000 | 1.000 |
| 0.25 | 0.221 | 0.779 | 0.800 |
| 0.50 | 0.640 | 0.360 | 0.667 |
| 1.00 | 1.000 | 0.000 | 0.500 |
| 1.50 | 0.852 | 0.148 | 0.400 |
| 2.00 | 0.640 | 0.360 | 0.333 |
| 3.00 | 0.360 | 0.640 | 0.250 |

The efficiency is bounded by one and peaks at critical coupling. The passive
fraction \(1/(1+\kappa)\) is a different quantity, not the efficiency. A
positive-real response has
\(\lvert\Gamma\rvert^2-1=-4Z_0\operatorname{Re}Z/\lvert Z+Z_0\rvert^2\le0\).
The passive no-work statement is scoped to passive states under unitary cyclic
operations; it is not a general energy no-go.

### KMS detailed balance

For a truncated oscillator with populations \(p_n\propto e^{-\beta\omega n}\),
the adjacent ratio is \(p_n/p_{n+1}=e^{\beta\omega}\).

| \(\beta\omega\) | \(p_0/p_1\) | \(e^{\beta\omega}\) |
|---:|---:|---:|
| 0.1 | 1.105171 | 1.105171 |
| 0.5 | 1.648721 | 1.648721 |
| 1.0 | 2.718282 | 2.718282 |
| 2.0 | 7.389056 | 7.389056 |
| 5.0 | 148.413159 | 148.413159 |

The modular flow is \(\tau=\beta t\). The horizon identification is a model
identification, not a theorem; QLF fixes \(S_{\rm BH}=A/4\) but has no KMS
content.

### Pole classification

| Object | Independent modes | Mass gap |
|---|---:|---|
| Gauge potential \(A^\mu\) | 0 | none |
| Whittaker \(F,G\) | 0 | none |
| Proca longitudinal | 1 | \(\omega_0=m_\gamma c^2/\hbar\) |
| Independent light scalar | 1 | \(\mu c\) |
| Medium longitudinal | 1 | medium-dependent |

The cavity realizes the light-scalar pole. The Proca vector in a conducting
cavity is a different boundary-value problem.

## What you are seeing

The tables are the three faces of one response. The first two rows are the
spectral face: the pole condition and its exact-to-lumped approximation. The
passive table is the contractive face: the efficiency reaches one at critical
coupling and never exceeds it. The KMS table is the thermal face: the ratio is
exactly detailed balance. The pole classification places the four scalar
objects at the end of the same map.

![Exact-to-lumped error, massive suppression, passive bound, and KMS ratio](../figures/helmholtz_response.png#only-light)
![Exact-to-lumped error, massive suppression, passive bound, and KMS ratio (dark)](../figures/helmholtz_response-dark.png#only-dark)

*Top left: exact-to-lumped relative error versus \(\alpha\), with the
\(\alpha/6\) line. Top right: massive correction versus \(\beta=\mu L\), exact
and predicted. Bottom left: passive two-mode efficiency and the different
passive fraction. Bottom right: KMS ratio for a truncated oscillator and
\(e^{\beta\omega}\). Model output, not a measurement.*

## Check

!!! question "Check"
    At which coupling \(\kappa\) is the efficiency \(\eta\) largest, and what is
    its value there? In the KMS table, what is \(p_0/p_1\) at
    \(\beta\omega=1\), and why is it exactly \(e\)?

??? note "Answer"
    \(\eta(\kappa)=4\kappa^2/(1+\kappa^2)^2\) reaches one at \(\kappa=1\);
    it never exceeds one for a passive response. In the KMS table,
    \(p_0/p_1=e^{\beta\omega}=e\) at \(\beta\omega=1\). The equality is detailed
    balance, not a fit: the Gibbs populations give the ratio exactly.

## What this establishes

One response function has a spectral face, a passive face, and a thermal face.
The pole condition, the contractivity bound, and the KMS ratio are properties of
the same object, not three separate facts. The theorem is on
[the cavity-response page](../study/helmholtz-response.md); the classification
is [the scalar sector](../study/scalar-sector.md).

## Reproduce

```bash
uv run python -m proofs.helmholtz_response
SCALAR_FIGURE_THEME=light uv run python -m sims.helmholtz_response --quick
uv run pytest -q tests/test_proofs_helmholtz_response.py \
  tests/test_sims_helmholtz_response.py
```

The sources are
[`proofs/helmholtz_response.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/helmholtz_response.py)
and
[`sims/helmholtz_response.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/helmholtz_response.py).

## What it does not show

!!! warning "Model, not measurement"
    This is a computational report, not a measurement. It reports symbolic
    certificates and numerical tables for the stated duct-cavity model; it does
    not measure a scalar field, a cavity, or a gravitational horizon.

The calculation assumes a linear field with a canonical kinetic term; a
one-dimensional neck with a Dirichlet aperture; Neumann cavity walls and a
lumped compliance; no end correction, radiation, or viscothermal loss; passive
response for the reflection bound; and a linear Gaussian bath for KMS.

The open conditions are a continuum existence theorem, a physical scalar sector
with the stated boundary conditions, and a horizon KMS theorem. This lab reports
the algebra and the tables; it does not close them.

## References

- [The cavity response](../study/helmholtz-response.md)
- [The scalar sector](../study/scalar-sector.md)
- [Simulation review](../figures/simulations.md)

**Previous:** [Lab 06 — The scalar map](scalar-sector.md) · **Next:** [Lab 08 — Exact to lumped](helmholtz-limit.md)
{: .lab-next }
