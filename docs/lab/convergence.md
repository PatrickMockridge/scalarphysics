# Computational lab: records, sectors, and residuals

**Companion:** [The convergence](../convergence.md)

!!! warning "Computational report, not a measurement"
    The tables below report certificate residuals, algebraic mode counts, and a
    numerical convergence. They are not measurements of a scalar channel and do
    not change any claim status.

## What is computed

The report runs nine independent certificates and one algebraic map:

| Certificate | What it checks | Source |
|---|---|---|
| Helmholtz | exact-to-lumped series and numerical convergence | [`proofs/helmholtz_limit.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/helmholtz_limit.py) |
| Scalar Helmholtz | field-agnostic condition and massive-scalar shift | [`proofs/scalar_helmholtz.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/scalar_helmholtz.py) |
| Clock field | ADM proper-time and unit-normal identities | [`proofs/clock_field.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/clock_field.py) |
| Sector map | block determinant and conditional mode count | [`proofs/sector_map.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/sector_map.py) |
| Kozyrev | delay, flux, and passive-response no-gos | [`proofs/kozyrev_telescope.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/kozyrev_telescope.py) |
| Stargate channel | binary-channel bounds | [`proofs/channel.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/channel.py) |
| Holofractal identities | PSU counting, proton relations, critical density, entropy | [`proofs/holofractal_identities.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/holofractal_identities.py) |
| Entropic gravity | screen entropy and Newtonian acceleration | [`proofs/entropic_gravity.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/entropic_gravity.py) |
| Thermal time | modular flow and KMS condition | [`proofs/thermal_time.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/thermal_time.py) |

The cross-check is
[`sims/sector_convergence.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/sector_convergence.py).

## Certificate residuals

| Check | Result |
|---|---|
| Helmholtz series residual through the retained order | 0 |
| Scalar Helmholtz massless residual | 0 |
| Scalar Helmholtz massive residual | 0 |
| Clock-field residuals, general diagonal metric | all 0 |
| Clock-field residuals, Schwarzschild | all 0 |
| Clock-field residuals, flat FLRW | all 0 |
| Sector determinant residual | 0 |
| Kozyrev no-go checks | all true |
| Channel checks | all true |
| Holofractal identity residuals | all 0 |
| Entropic-gravity residuals | all 0 |
| Thermal-time flow and KMS residuals | all 0 |

The symbolic residuals are zero for the identities they test. They are not
statements about nature. The clock certificate checks local algebra, not the
Einstein equations. The Helmholtz certificate is field-agnostic; the scalar
realization is a theorem for an independent scalar field with Neumann cavity
walls and a Dirichlet aperture.

## The record map

| Record | Assignment | New independent modes |
|---|---|---|
| Whittaker | Maxwell representation | 0 |
| Tesla | Maxwell boundary-value application | 0 |
| Kozyrev | conditional \(\chi\) block | 1 |
| Stargate | channel case, not a block | 0 |

The Stargate record contributes no block by itself. It embeds in the
\(\phi\) sector only after \((g,h,D,N)\) and a field equation are specified.

## Mode counts

| Scenario | Maxwell | \(\phi\) | \(\chi\) | Total |
|---|---|---|---|---|
| Maxwell only | 2 | 0 | 0 | 2 |
| Maxwell plus Kozyrev | 2 | 0 | 1 | 3 |
| Maxwell plus both scalars | 2 | 1 | 1 | 4 |

At zero cross-coupling the determinant is the block product

\[
\det M_0=q_m^2q_\phi q_\chi.
\]

![Record contributions and conditional mode counts](../figures/sector_convergence.png#only-light)
![Record contributions and conditional mode counts (dark)](../figures/sector_convergence-dark.png#only-dark)

*The left panel is the new-mode count for each record. The right panel is the
conditional total. The Stargate record adds no mode as a case; Kozyrev adds one
conditional scalar mode.*

## Helmholtz convergence

| \(\alpha\) | Exact \(x\) | Lumped \(x\) | Relative error | Error divided by \(\alpha\) |
|---|---|---|---|---|
| \(1.0\times10^{-4}\) | 0.00999983 | 0.01000000 | \(-1.6666\times10^{-5}\) | \(-0.166664\) |
| \(1.0\times10^{-3}\) | 0.03161751 | 0.03162278 | \(-1.6664\times10^{-4}\) | \(-0.166636\) |
| \(1.0\times10^{-2}\) | 0.09983364 | 0.10000000 | \(-1.6636\times10^{-3}\) | \(-0.166361\) |
| \(3.0\times10^{-2}\) | 0.17234380 | 0.17320508 | \(-4.9726\times10^{-3}\) | \(-0.165753\) |

The fitted slopes are \(0.999177\) against \(\alpha\) and \(2.001341\) against
\(x\). The full table and the derivation are in
[the Helmholtz convergence lab](helmholtz-limit.md).

## Massive-scalar Helmholtz

The same condition holds for a massive scalar with \(x=\kappa L\) and
\(\kappa^2=\omega^2/c^2-\mu^2\). The mass shifts the leading frequency and
suppresses the finite-length correction:

| \(\beta=\mu L\) | Relative error | Predicted |
|---:|---:|---:|
| 0 | \(-1.664\times10^{-3}\) | \(-1.667\times10^{-3}\) |
| 1 | \(-1.646\times10^{-5}\) | \(-1.650\times10^{-5}\) |
| 5 | \(-6.646\times10^{-7}\) | \(-6.664\times10^{-7}\) |
| 10 | \(-1.662\times10^{-7}\) | \(-1.667\times10^{-7}\) |

The full table is in [the Helmholtz convergence lab](helmholtz-limit.md).

## Holofractal identities

| Quantity | Value |
|---|---:|
| \(r_p/\bar\lambda_p\), muonic 2010 | 4.0029 |
| \(r_p/\bar\lambda_p\), CODATA 2018 | 4.0008 |
| \(r_p/\bar\lambda_p\), CODATA 2014 | 4.1610 |
| \(\rho_l/\eta_H\) | \(8.532854\times10^{-27}\) kg m\(^{-3}\) |
| \(\rho_{\rm crit}\) | \(8.532855\times10^{-27}\) kg m\(^{-3}\) |
| \(\eta_p/(S_{\rm BH}/k_B)\) | 5.092958 |
| \(t_p\) | \(1.7631\times10^{-23}\) s |
| \(1-v/c\) | \(4.3569\times10^{-78}\) |

The proton-radius rows are the empirical near-hit; the density, entropy, and
time rows are identities or conditional identifications. The full report is in
[the holofractal identities lab](holofractal-identities.md).

## Kozyrev and channel checks

| Quantity | Value |
|---|---|
| Delay to 1 AU at \(c_2=700\) km/s | 2.4735 days |
| Delay from Sirius | \(3.68\times10^3\) years |
| Flux of a \(1/r\) profile | grows as \(4\pi r\) |
| Flux of a \(1/r^2\) profile | constant \(4\pi\) |
| Passive group delay at 118 Hz, \(Q=20\) | 0.05395 s |
| Required \(Q\) for 2.47 days at 1 kHz | \(6.70\times10^8\) |
| Channel at \(g=0\) | zero bits, chance accuracy |
| Channel at \(g=1\) | one bit per use |

These are arithmetic and finite-model results. The channel value \(g\) is not
measured, and the Kozyrev model has no field equation for \(c_2\).

## Reproduce

```bash
uv run python -m sims.sector_convergence --quick
uv run pytest -q tests/test_sims_sector_convergence.py
```

The report is deterministic. It writes
`artifacts/sector_convergence/result.json`; the figure is copied to
`docs/figures/` by the figure target.

## What this does not show

- No measured scalar or longitudinal mode.
- No detection of the Kozyrev effect.
- No field equation for the Stargate channel.
- No change to any claim status.

## References

- [The convergence](../convergence.md)
- [The Helmholtz convergence lab](helmholtz-limit.md)
- [The earth-return lab](thread-integration.md)
- [The Stargate channel case](../stargate/channel.md)
- [Simulation review](../figures/simulations.md)
