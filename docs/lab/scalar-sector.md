# Computational lab: the scalar-sector classification

**Companion:** [the scalar sector](../study/scalar-sector.md),
[the Helmholtz lab](helmholtz-limit.md), and
[the convergence](convergence.md)

!!! warning "Computational report, not a measurement"
    This page reports symbolic certificates and numerical tables. The
    classification is plane-wave and mode-level; the Whittaker reconstruction
    is exact for nonzero transverse wavevector; the Proca weight is a model
    mass-term fraction. It is not a measurement of a scalar field, a
    longitudinal vacuum mode, or a Tesla channel.

## The classification

The five rows are the invariant-content classification of
[the scalar sector](../study/scalar-sector.md). The first two rows describe the
same two transverse polarizations; the third and fourth are genuine additional
degrees of freedom; the fifth is a medium mode.

| Object | Independent modes | Mass gap | Detection |
|---|---:|---|---|
| Gauge potential \(A^\mu\) | 0 | none | nothing gauge invariant |
| Whittaker \(F,G\) | 0 | none | the two transverse polarizations |
| Proca longitudinal | 1 | \(\omega_0=m_\gamma c^2/\hbar\) | a mode above the photon-mass bound |
| Independent light scalar | 1 | \(\mu c\) | a fifth force or \(\varphi F^2\) coupling |
| Medium longitudinal | 1 | medium-dependent | a plasma or waveguide mode |

## C1: null-wave invariants

For a plane wave with \(k^2=0\) and \(k\cdot\varepsilon=0\), the certificate
gives

| Quantity | Value |
|---|---|
| \(k^2\) | 0 |
| \(k\cdot\varepsilon\) | 0 |
| \(F_{\mu\nu}F^{\mu\nu}\) | 0 |
| \(F_{\mu\nu}\tilde F^{\mu\nu}\) | 0 |
| \(\mathbf E\cdot\mathbf B\) | 0 |

The longitudinal part of \(\mathbf A\) is pure gauge; the certificate reuses
the gauge residuals from
[`proofs/em_symbolic.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/em_symbolic.py).

## C2: Whittaker reconstruction

The basis \(\mathbf e_F=k^2\hat{\mathbf z}-k_z\mathbf k\) and
\(\mathbf e_G=-\omega\,\mathbf k\times\hat{\mathbf z}\) has Gram determinant
\(k_T^4k^4\). The reconstruction is exact for \(k_T\neq0\); the determinant
collapses at the degenerate axis. The table uses a unit wavevector at angle
\(\theta\) from the Hertz axis.

| \(\theta\) (deg) | \(k_T^2\) | Gram determinant | Maximum error |
|---:|---:|---:|---:|
| 5 | 0.00760 | \(5.770\times10^{-5}\) | 0 |
| 15 | 0.0670 | \(4.487\times10^{-3}\) | \(2.8\times10^{-17}\) |
| 30 | 0.250 | \(6.250\times10^{-2}\) | \(5.6\times10^{-17}\) |
| 45 | 0.500 | \(2.500\times10^{-1}\) | 0 |
| 60 | 0.750 | \(5.625\times10^{-1}\) | 0 |
| 85 | 0.992 | \(9.849\times10^{-1}\) | 0 |

The error is machine zero away from the degenerate axis. The determinant is
the rank diagnostic: it goes to zero as \(\theta\to0\), where both basis
vectors collapse. That is a coordinate choice, not a new mode.

## C3: Proca longitudinal weight and the PDG threshold

The longitudinal weight is \(w_L=\omega_0^2/\omega^2\). At twice the cutoff it
is \(1/4\); it rises to one at the cutoff and vanishes in the massless limit.

| \(\omega/\omega_0\) | \(w_L\) |
|---:|---:|
| 1.0 | 1.000 |
| 1.5 | 0.444 |
| 2.0 | 0.250 |
| 3.0 | 0.111 |
| 5.0 | 0.040 |
| 10.0 | 0.010 |

The PDG bound \(m_\gamma<10^{-18}\ \mathrm{eV}/c^2\) gives

\[
f_0<2.417989\times10^{-4}\ \mathrm{Hz}
=242\ \mu\mathrm{Hz},
\qquad
\omega_0<1.519\times10^{-3}\ \mathrm{rad\,s^{-1}} .
\]

A 100 MHz mode needs \(4.135667\times10^{-7}\ \mathrm{eV}/c^2\), about
\(4.1\times10^{11}\) times the bound.

## C4: the light-scalar operator

The independent scalar has \(\omega^2=c^2k^2+\mu^2c^2\) and one mode. The
operator \(\varphi F_{\mu\nu}F^{\mu\nu}\) has dimension five; the suppressed
term \((\varphi/\Lambda)F_{\mu\nu}F^{\mu\nu}\) has dimension four. At zero
coupling the quadratic form is block diagonal.

## C5: the two-mode transfer bound

For two passively coupled linear modes,

\[
\eta(\kappa)=\frac{4\kappa^2}{(1+\kappa^2)^2},
\qquad
1-\eta(\kappa)=\frac{(\kappa^2-1)^2}{(1+\kappa^2)^2}.
\]

| \(\kappa\) | \(\eta\) | \(1-\eta\) |
|---:|---:|---:|
| 0.00 | 0.000 | 1.000 |
| 0.25 | 0.221 | 0.779 |
| 0.50 | 0.640 | 0.360 |
| 1.00 | 1.000 | 0.000 |
| 1.50 | 0.852 | 0.148 |
| 2.00 | 0.640 | 0.360 |
| 3.00 | 0.360 | 0.640 |

The maximum is one at critical coupling. The bound is a two-port passive
model; a third port, active gain, or a non-Maxwell field equation is a
different model. The Lean anchor is
`ScalarPhysics.Integration.TeslaTransfer.two_mode_efficiency_le_one`.

![Proca longitudinal weight and Whittaker rank diagnostic](../figures/scalar_sector.png#only-light)
![Proca longitudinal weight and Whittaker rank diagnostic (dark)](../figures/scalar_sector-dark.png#only-dark)

*Left: the Proca weight \(\omega_0^2/\omega^2\) on log-log axes; the cutoff is
at \(\omega/\omega_0=1\), and the massless limit is zero. Right: the Whittaker
Gram determinant versus the angle from the Hertz axis; it collapses at the
degenerate axis and is nonzero elsewhere. Both are model diagnostics.*

![Two-mode transfer efficiency and a passive fraction](../figures/coupled_modes.png#only-light)
![Two-mode transfer efficiency and a passive fraction (dark)](../figures/coupled_modes-dark.png#only-dark)

*The solid curve is the two-mode efficiency
\(4\kappa^2/(1+\kappa^2)^2\); the dashed curve is the different passive
fraction \(1/(1+\kappa)\). The efficiency peaks at one at critical coupling.*

## Reproduce

```bash
uv run python -m proofs.scalar_sector
uv run python -m proofs.coupled_modes
SCALAR_FIGURE_THEME=light uv run python -m sims.scalar_sector --quick
SCALAR_FIGURE_THEME=light uv run python -m sims.coupled_modes --quick
uv run pytest -q tests/test_proofs_scalar_sector.py \
  tests/test_proofs_coupled_modes.py \
  tests/test_sims_scalar_sector.py \
  tests/test_sims_coupled_modes.py
```

The sources are
[`proofs/scalar_sector.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/scalar_sector.py),
[`proofs/coupled_modes.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/coupled_modes.py),
[`sims/scalar_sector.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/scalar_sector.py),
and
[`sims/coupled_modes.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/coupled_modes.py).

## What the calculation assumes

- Four-dimensional Minkowski space with signature \((+,-,-,-)\).
- A plane-wave mode; the Whittaker reconstruction is for a fixed axis with
  \(k_T\neq0\).
- The Proca mass parameter \(m_\gamma\); the light scalar has its own mass and
  a dimension-five coupling.
- The two-mode bound is a two-port passive linear model.

The open conditions are the continuum Whittaker existence theorem (gap G6), a
physical scalar sector with the stated boundary conditions, and a third port or
gain for a Tesla scalar channel. The lab reports the algebra and the numerical
tables; it does not close those conditions.

## References

- [The scalar sector](../study/scalar-sector.md)
- [The Helmholtz convergence lab](helmholtz-limit.md)
- [The convergence](convergence.md)
- [Simulation review](../figures/simulations.md)
