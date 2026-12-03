# Computational lab: the cavity response

**Companion:** [the cavity response](../study/helmholtz-response.md),
[the Helmholtz convergence lab](helmholtz-limit.md), and
[the convergence](convergence.md)

!!! warning "Computational report, not a measurement"
    This page reports symbolic certificates and numerical tables. The exact
    condition is a model theorem for the stated one-dimensional duct-cavity
    boundary-value problem. The passive bound is scoped to passive linear
    response and equilibrium; the KMS ratio is a linear Gaussian Gibbs
    identity. The horizon identification is a model identification, not a
    theorem. It is not a measurement of a scalar field, a cavity, or a
    gravitational horizon.

## The model

A linear field \(u\) with \((\Box-\mu^2)u=0\) in a cavity of volume \(V\) with
Neumann walls, a neck of length \(L\) and area \(S\), a Dirichlet aperture, and
a lumped compliance \(C=V/(\rho c^2)\) has the response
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

## Exact-to-lumped convergence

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

## Massive-scalar suppression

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

## Passive bound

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
positive-real response has \(|\Gamma|^2-1=-4Z_0\operatorname{Re}Z/|Z+Z_0|^2\le0\).
The passive no-work statement is scoped to passive states under unitary cyclic
operations; it is not a general energy no-go.

## KMS detailed balance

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

## Pole classification

| Object | Independent modes | Mass gap |
|---|---:|---|
| Gauge potential \(A^\mu\) | 0 | none |
| Whittaker \(F,G\) | 0 | none |
| Proca longitudinal | 1 | \(\omega_0=m_\gamma c^2/\hbar\) |
| Independent light scalar | 1 | \(\mu c\) |
| Medium longitudinal | 1 | medium-dependent |

The cavity realizes the light-scalar pole. The Proca vector in a conducting
cavity is a different boundary-value problem.

![Exact-to-lumped error, massive suppression, passive bound, and KMS ratio](../figures/helmholtz_response.png#only-light)
![Exact-to-lumped error, massive suppression, passive bound, and KMS ratio (dark)](../figures/helmholtz_response-dark.png#only-dark)

*Top left: exact-to-lumped relative error versus \(\alpha\), with the
\(\alpha/6\) line. Top right: massive correction versus \(\beta=\mu L\), exact
and predicted. Bottom left: passive two-mode efficiency and the different
passive fraction. Bottom right: KMS ratio for a truncated oscillator and
\(e^{\beta\omega}\).*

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

## What the calculation assumes

- A linear field with a canonical kinetic term.
- One-dimensional neck with a Dirichlet aperture.
- Neumann cavity walls and a lumped compliance.
- No end correction, radiation, or viscothermal loss.
- Passive response for the reflection bound; linear Gaussian bath for KMS.
- Plane-wave/mode-level classification.

The open conditions are a continuum existence theorem, a physical scalar
sector with the stated boundary conditions, and a horizon KMS theorem. The lab
reports the algebra and the numerical tables; it does not close those
conditions.

## References

- [The cavity response](../study/helmholtz-response.md)
- [The Helmholtz convergence lab](helmholtz-limit.md)
- [The convergence](convergence.md)
- [Simulation review](../figures/simulations.md)
