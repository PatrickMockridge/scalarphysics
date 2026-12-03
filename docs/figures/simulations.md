# Simulation review: lab page, diagram, source

Each simulation has a static diagram in this directory and a lab page where the
model is interactive or the computation is reported. Python source is linked on
GitHub with an absolute URL; the docs do not use repository-relative `sims/`
links because those paths are not published by GitHub Pages.

| Simulation | What it computes | Lab page | Diagram | Source |
|---|---|---|---|---|
| `whittaker_dipole.py` | Whittaker/Hertz \(F,G\) reconstruction of a dipole; \(\nabla\cdot\mathbf E\) and wave residuals | [TE/TM lab](../lab/te-tm-decomposition.md), [near/far lab](../lab/near-far-dipole.md) | [diagram](whittaker_dipole.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/whittaker_dipole.py) |
| `gauge_invariance.py` | Two gauge representatives with invariant fields | [gauge lab](../lab/gauge-invariance.md) | [diagram](gauge_invariance.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/gauge_invariance.py) |
| `te_tm_decomposition.py` | TE/TM basis, power fractions, Proca longitudinal weight | [TE/TM lab](../lab/te-tm-decomposition.md) | [diagram](te_tm_decomposition.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/te_tm_decomposition.py) |
| `near_far_field.py` | \(1/r^3\), \(1/r^2\), \(1/r\) separation and Larmor check | [near/far lab](../lab/near-far-dipole.md) | [diagram](near_far_field.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/near_far_field.py) |
| `tesla_resonator.py` | Coupled LC normal modes and exchange efficiency | [Tesla resonator lab](../lab/tesla-resonator.md) | [diagram](tesla_resonator.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/tesla_resonator.py) |
| `proca_dispersion.py` | Proca dispersion, group velocity, required mass | [Proca lab](../lab/proca-longitudinal.md) | [diagram](proca_dispersion.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/proca_dispersion.py) |
| `earth_ionosphere.py` | Ideal Schumann cavity modes vs observed values | [Schumann cavity lab](../lab/schumann-cavity.md) | [diagram](earth_ionosphere.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/earth_ionosphere.py) |
| `helmholtz_limit.py` | Exact duct-cavity resonance versus the lumped Helmholtz limit | [Helmholtz convergence lab](../lab/helmholtz-limit.md) | [diagram](helmholtz_limit.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/helmholtz_limit.py) |
| `helmholtz_scalar.py` | Scalar realization of the duct-cavity condition and the massive-scalar shift | [Helmholtz convergence lab](../lab/helmholtz-limit.md) | [diagram](helmholtz_scalar.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/helmholtz_scalar.py) |
| `helmholtz_response.py` | Exact-to-lumped response, massive shift, passive bound, KMS detailed balance, and pole classification | [Cavity-response lab](../lab/helmholtz-response.md) | [diagram](helmholtz_response.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/helmholtz_response.py) |
| `detection_snr.py` | Matched-filter SNR and minimum detectable amplitude | [Detection SNR lab](../lab/detection-snr.md) | [diagram](detection_snr.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/detection_snr.py) |
| `kozyrev_causal.py` | Kozyrev force ratios, \(c_2\) values, delays, and frame-dragging comparison | [Kozyrev consistency lab](../lab/kozyrev-consistency.md) | [diagram](kozyrev_causal.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/kozyrev_causal.py) |
| `convergence_summary.py` | Four decisive records: Whittaker reconstruction, Tesla near/far baseline, Kozyrev nulls, Stargate counts | [The convergence lab](../lab/convergence.md) | [diagram](convergence_summary.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/convergence_summary.py) |
| `sector_convergence.py` | Record contributions, block determinant, conditional mode counts, and certificate residuals | [The convergence lab](../lab/convergence.md) | [diagram](sector_convergence.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/sector_convergence.py) |
| `stargate_evidence.py` | Resolution ladder, Bayes-factor audit, finite channel MI/accuracy, and the organizing-hypothesis rubric | [Stargate channel case](../stargate/channel.md), [convergence lab](../lab/convergence.md) | [diagram](stargate_evidence.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/stargate_evidence.py) |
| `thread_integration.py` | Three-sector ansatz, ground/inductive/radiated near-tower paths, validity edges, and matching efficiency | [Earth-return lab](../lab/thread-integration.md) | [diagram](thread_integration.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/thread_integration.py) |
| `holofractal_identities.py` | PSU counts, proton-radius near-hit, critical-density identity, entropy ratio, and proton clock | [Holofractal identities lab](../lab/holofractal-identities.md) | [diagram](holofractal_identities.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/holofractal_identities.py) |
| `scalar_sector.py` | Four scalar objects, Whittaker rank diagnostic, Proca weight and PDG threshold, light-scalar dimensions | [Scalar-sector lab](../lab/scalar-sector.md) | [diagram](scalar_sector.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/scalar_sector.py) |
| `coupled_modes.py` | Passive two-mode transfer efficiency, complement, and passive fraction | [Scalar-sector lab](../lab/scalar-sector.md) | [diagram](coupled_modes.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/coupled_modes.py) |
| `horizon_thermodynamics.py` | Horizon object, H1-H4/H7 chain, proton and Hubble numbers, QLF normalization comparison | [Horizon thermodynamics lab](../lab/horizon-thermodynamics.md) | [diagram](horizon_thermodynamics.png) | [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/horizon_thermodynamics.py) |

The lab pages include browser models and computational reports, not
measurements. The PNGs are static fallbacks generated by the same scripts under
`artifacts/`; run `make figures` to regenerate both light and dark variants.
