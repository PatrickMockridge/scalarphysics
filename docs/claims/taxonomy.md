# Scalar-wave claim taxonomy

Each claim is steelmanned, formalized, and assigned an evidence tier and status.
The tiers and status vocabulary are defined in
[How claims are judged](how-we-grade.md); the compact version is in
[Start here](../start-here.md). For the cross-claim synthesis, see
[the evidence map](../essays/0004-evidence-map.md). For test designs, see
[the experiment protocols](../experiments/index.md). For the gaps no claim
closes, see [the open questions](../open-questions.md).

## helmholtz-scalar-cavity

- **Steelman:** a linear scalar field in a cavity with Neumann walls, a
  Dirichlet aperture, and a lumped compliance has one response function. Its
  pole condition is exact-to-lumped, its passive face is contractive, and its
  thermal face is KMS. The four scalar objects are distinct pole types, and the
  four traditions are parameter regimes of the same response where they supply
  a field equation and boundary conditions.
- **Formalization:** \(\kappa L\tan(\kappa L)=\alpha\),
  \(\kappa^2=\omega^2/c^2-\mu^2\), \(\alpha=SL/V\);
  \(\omega_0^2=c^2\mu^2+c^2S/(LV)\);
  \(\omega/\omega_0-1=-(\alpha/6)\alpha/(\mu^2L^2+\alpha)+O(\alpha^2)\);
  \(\lvert\Gamma\rvert\le1\) for \(\operatorname{Re}Z\ge0\);
  \(\eta(\kappa)=4\kappa^2/(1+\kappa^2)^2\le1\);
  \(S(\omega)=e^{\beta\omega}S(-\omega)\).
- **Signature:** the exact-to-lumped frequency shift, the passive transfer
  bound, the KMS detailed-balance ratio, and the pole-type classification.
- **Constraints:** one-dimensional neck; lumped cavity; no end correction,
  radiation, or viscothermal loss; passive/equilibrium scope. The horizon
  identification is a model identification, not a theorem.
- **Test:** symbolic and numerical certificates in
  `proofs/helmholtz_response.py` and `sims/helmholtz_response.py`; see the
  [response lab](../lab/helmholtz-response.md).
- **Status:** `established` mathematics.
- **Upgrade condition:** a physical scalar detection or a continuum existence
  theorem would move the bridge/empirical axes; a horizon KMS theorem would
  move `horizon_identification` from a model identification to a theorem.
- **Sources:** `whittaker-1904-two-scalars`, `maxwell-1873-treatise`, `pdg-2025-photon`, `ford-roman-1995`.

## whittaker-decomposition

- **Steelman:** every source-free electromagnetic field admits an exact
  two-scalar (Hertz) representation. This is a useful TE/TM decomposition and a
  legitimate calculational tool.
- **Formalization:** two scalars \(F,G\) with \(\Box F=\Box G=0\); fields
  constructed from \(\hat{\mathbf z}F\) and \(\hat{\mathbf z}G\).
- **Signature:** none beyond standard EM. The representation must reproduce
  Maxwell exactly.
- **Constraints:** it is an identity. Two scalars encode two transverse
  polarizations; there is no third propagating mode in vacuum.
- **Test:** numerical reconstruction and \(\nabla\cdot\mathbf E=0\); see the
  [TE/TM animation](../lab/te-tm-decomposition.md), the
  [diagram](../figures/whittaker_dipole.png), and the Python
  [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/whittaker_dipole.py).
- **Status:** `established` mathematics.
- **Upgrade condition:** not applicable to the representation theorem; a detected
  longitudinal vacuum mode would upgrade `longitudinal-vacuum`, not this claim.
- **Sources:** `maxwell-1865-dynamical`, `maxwell-1873-treatise`, `heaviside-1892-electrical-papers`, `heaviside-1893-electromagnetic-theory`, `hertz-1893-electric-waves`, `whittaker-1903-pde`, `whittaker-1904-two-scalars`.

## light-scalar-field

- **Steelman:** a light scalar coupled to \(F_{\mu\nu}\tilde F^{\mu\nu}\) or to
  matter is a legitimate dark-sector hypothesis, not automatically pseudoscience.
- **Formalization:** \(\mathcal L\supset \frac12(\partial\phi)^2-\frac12m_\phi^2\phi^2+\frac{g}{4}\phi F\tilde F\)
  or a dilaton coupling.
- **Signature:** polarization rotation, fifth forces, Casimir-force deviations,
  cavity frequency shifts.
- **Constraints:** CAST, ADMX, torsion-balance, and Casimir experiments; no
  detection to date.
- **Test:** a pre-registered precision cavity/optics or short-range-force
  experiment over a stated coupling range.
- **Status:** no detection; parameter space tightly constrained.
- **Upgrade condition:** a replicated detection of a light scalar coupling with a
  specified mass and coupling strength, inconsistent with background.
- **Sources:** `goldhaber-nieto-2010`, `pdg-2025-photon`.

## longitudinal-vacuum

- **Steelman:** if the photon has a small mass, the Proca field has three
  polarizations; the longitudinal mode is a real physical possibility.
- **Formalization:** \(\partial_\mu F^{\mu\nu}+(m_\gamma c/\hbar)^2A^\nu=0\);
  \(\omega^2=c^2k^2+(m_\gamma c^2/\hbar)^2\).
- **Signature:** \(\mathbf E\parallel\mathbf k\); a cutoff
  \(\omega_0=m_\gamma c^2/\hbar\); anomalous Coulomb law; frequency-dependent
  propagation.
- **Constraints:** PDG benchmark \(m_\gamma<10^{-18}\) eV/\(c^2\). A 100 MHz
  longitudinal mode would require \(m_\gamma\approx4.1\times10^{-7}\) eV/\(c^2\),
  excluded by many orders of magnitude.
- **Test:** cavity/antenna null test; dispersion measurement; see the
  [Proca animation](../lab/proca-longitudinal.md), the
  [diagram](../figures/proca_dispersion.png), and the Python
  [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/proca_dispersion.py).
- **Status:** no evidence; strongly constrained.
- **Upgrade condition:** a cavity/beam detection of a longitudinal vacuum mode at
  a frequency implying a photon mass above the current bound, independently
  replicated with systematics excluded.
- **Sources:** `pdg-2025-photon`, `goldhaber-nieto-2010`, `proca-1936`.

## tesla-non-hertzian

- **Steelman:** Tesla's high-Q resonant coupling, near-field power transfer, and
  Earth-ionosphere cavity ideas are physically meaningful. Modern wireless power
  and Schumann resonances are real descendants.
- **Formalization:** coupled LC resonators, mutual inductance \(k\), cavity modes,
  \(1/r^3\) quasi-static coupling.
- **Signature:** resonance at cavity eigenfrequencies (observed fundamental near
  7.8 Hz), high \(Q\), strong near-field enhancement, efficiency falling with
  distance.
- **Constraints:** finite cavity \(Q\); near-field coupling is not over-unity; no
  demonstrated superluminal or free-energy transmission; the patents describe
  conventional electromagnetic apparatus.
- **Test:** calibrated two-coil efficiency vs distance; Schumann observation;
  see the [coupled-resonator diagram](../figures/tesla_resonator.png), the
  [Schumann diagram](../figures/earth_ionosphere.png), and the Python sources
  [tesla_resonator.py](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/tesla_resonator.py)
  and
  [earth_ionosphere.py](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/earth_ionosphere.py).
- **Status:** engineering core `supported`; "scalar" interpretation
  `unsupported`.
- **Anchor:** the near-tower earth-return model on
  [the convergence page](../convergence.md#the-wardenclyffe-premise-and-the-scaled-tesla-anchor)
  is a conditional consistency check, not an upgrade. The frozen status is
  unchanged.
- **Upgrade condition:** a replicated long-distance transfer whose distance or
  shielding dependence cannot be fit by near-field, ground-return, or cavity
  models.
- **Sources:** Tesla patents; `schumann-1952`; `tesla-franklin-1893`;
  `tesla-century-1900`; `tesla-1919-true-wireless`; `tesla-cs-notes-1978`;
  `nyt-tesla-fire-1895`; `carlson-tesla-2013`;
  `carlson-harnessing-earth-2007`.

## stargate-rv

- **Steelman:** the program was real, funded, and reported some statistically
  interesting results; the documents deserve historical study.
- **Formalization:** forced-choice/free-response protocols, hit rate \(p\),
  effect size, blinding, pre-registration.
- **Signature:** above-chance hit rate under blinded conditions, replicable
  across laboratories.
- **Constraints:** protocol flaws, sensory leakage, publication/selection bias,
  and failure of independent replication under tight controls; the 1995 AIR
  evaluation concluded that operational utility and reliable replicability had
  not been demonstrated, while the statistical dispute (Utts vs. Hyman)
  continues.
- **Test:** a pre-registered, blinded, adequately powered replication; the
  sensitivity design can use the [SNR diagram](../figures/detection_snr.png)
  and the Python
  [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/detection_snr.py).
- **Status:** `contested`; no reliable evidence under controls.
- **Upgrade condition:** a pre-registered, blinded replication with a stable
  effect size across laboratories and no evidence of sensory leakage.
- **Sources:** `mumford-rose-goslin-1995`, `utts-1995`.

## kautz-thoughts

- **Steelman:** a scalar field coupled to neural activity could carry decodable
  thought content. Neural activity has electromagnetic correlates, so the
  extension is not arbitrary; the strongest version specifies a field, a
  coupling, a receiver, a decoder, and a noise model.
- **Formalization:** a scalar field \(\phi(x,t)\) with mass \(m\) and coupling
  \(g\) to neural activity \(J_{\rm neural}\), a receiver \(h\), a noise model,
  and a decoder \(D\). The slogan "thoughts are scalar waves" is a metaphor;
  the testable claim is that a blinded held-out decoder recovers \(T\) from
  \(y\) above chance and \(I(T;Y)>0\). The field equation is our reconstruction,
  not the claimant's.
- **Signature:** held-out decoder accuracy and mutual information above chance,
  with a measured field correlate and a coupling confidence interval excluding
  zero.
- **Constraints:** no primary document states the coupling or encoding; the
  slogan appears only in the uploader description; the corpus puts scalar and
  thought on zero shared pages and zero shared scalar contexts (two documents
  mention both terms); any EM scalar or longitudinal version inherits the
  photon-mass bound; a new spin-0 field is constrained by fifth-force and
  dark-sector searches; no replicated blinded RV effect with a measured field
  correlate has been demonstrated under controls.
- **Test:** a pre-registered blinded decoder on held-out trials with a defined
  field model, receiver, and noise model; no above-chance accuracy or a coupling
  confidence interval including zero kills the claim.
- **Status:** `unsubstantiated` (T6); restated as a testable channel, status
  unchanged.
- **Upgrade condition:** a primary document that states the neural scalar
  coupling or encoding, or a replicated blinded decoder with a measured field
  correlate and a coupling confidence interval excluding zero.
- **Sources:** `ia-project-stargate-scalar-waves`, `pdg-2025-photon`,
  `mumford-rose-goslin-1995`, `utts-1995`.

## zero-point-extraction

- **Steelman:** quantum vacuum energy is real; Casimir and Lamb effects are
  measured.
- **Formalization:** QED vacuum energy, Casimir force, energy conditions.
- **Signature:** Casimir force; no net extractable work from an equilibrium
  vacuum.
- **Constraints:** thermodynamics and quantum inequalities; no validated
  over-unity device; calorimetry is difficult but the burden is on the claimant.
- **Test:** calorimetric null test; a null-energy-conversion search with a
  pre-registered protocol.
- **Status:** vacuum energy `established`; extraction `unsupported`.
- **Upgrade condition:** a replicated calorimetric net-energy gain that excludes
  conventional sources and respects the relevant quantum inequalities.
- **Sources:** `casimir-1948`, `lamb-retherford-1947`, `ford-roman-1995`.

## electrogravitics

- **Steelman:** asymmetric capacitors produce thrust (Biefeld-Brown), and
  high-voltage phenomena are real.
- **Formalization:** electrohydrodynamic ion wind and momentum flux.
- **Signature:** thrust scales with ion current and voltage; it disappears in
  vacuum if ion wind is the cause.
- **Constraints:** vacuum thrust-balance tests; no reproducible gravity-like
  effect.
- **Test:** vacuum chamber thrust balance with current/voltage diagnostics.
- **Status:** conventional ion wind; no antigravity.
- **Upgrade condition:** a reproducible vacuum thrust that cannot be explained by
  ion wind, outgassing, or electromagnetic interaction with the chamber.
- **Sources:** `bahder-fazi-2003`.

## kozyrev-causal-mechanics

- **Steelman:** a parity-odd scalar coupled to rotation and entropy is a
  coherent, testable hypothesis. Kozyrev's linear force law is a definite
  enough model to formalize, and the laboratory claim has been tested.
- **Formalization:** a claimed pseudo-scalar \(c_2=dx/dt\), a force pair
  \(\Delta\Phi+\Delta R=0\), and an additional axial force of order
  \((u/c_2)F_0\) along the spin axis. "Time density" is described verbally;
  no field equation, units, gradient, Lagrangian, or coupling is supplied.
- **Signature:** a rotation-dependent weight or pendulum deflection
  proportional to weight and rotation speed; a claimed variable time density;
  a claimed unshielded \(1/r\) influence; planetary asymmetry.
- **Constraints:** precision gyroscope-weighing experiments report nulls at or
  below the \(10^{-6}\) level, far below the claimed \(10^{-5}\); the 1960
  Academy commission found no Saturn asymmetry and attributed Jupiter's
  apparent asymmetry to banding; Shikhobalov records opposite \(c_2\) signs
  across Kozyrev's papers; a static conservative radial \(1/r\) force in three
  dimensions conflicts with constant Gauss flux; a finite \(c_2\) contradicts
  instantaneous influence.
- **Test:** blinded torsion-balance/gyroscope protocol with thermal, vibration,
  electrostatic, and bearing controls; arithmetic and no-go checks are shown in
  the [Kozyrev diagram](../figures/kozyrev_causal.png), with the Python
  [source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/kozyrev_causal.py)
  on GitHub.
- **Status:** `no reliable evidence`; primary effect falsified by null
  replications; reconstruction only.
- **Upgrade condition:** an independent, controlled replication of the
  rotation-dependent weight change at the claimed \(10^{-5}\) level, or a
  complete axiomatization that derives \(c_2\) and the force law.
- **Sources:** `kozyrev-1958-causal-mechanics`, `kozyrev-1967-possibility`,
  `kozyrev-1971-possibility`, `kozyrev-selected-works-1991`,
  `kozyrev-1960-commission`, `levich-1996-time`,
  `shikhobalov-1996-critique`, `faller-1990-gyro-null`,
  `quinn-picard-1990-gyro-null`, `nitschke-wilmarth-1990-gyro-null`,
  `imanishi-1991-gyro-null`, `lorincz-tajmar-2015-gyro-null`.

## Cross-cutting note

A mathematical representation (`whittaker-decomposition`) can be true while a
physical channel claim (`longitudinal-vacuum`) is false or unobserved. Keep the
two separate. A document can show that a program considered a mechanism without
showing that the mechanism works; [the Stargate channel case](../stargate/channel.md)
records the missing parameters. For the mathematical convergence of the records,
see [the convergence](../convergence.md).

## Reference

### Claim matrix

<!-- BEGIN GENERATED: taxonomy.matrix -->
| ID | Claim | Strongest steelman | Tier | Status |
|---|---|---|---|---|
| `helmholtz-scalar-cavity` | A linear scalar cavity has a response function whose poles, passive bound, and KMS face unify the scalar claims. | The exact-to-lumped limit, the passive bound, and the KMS face are theorems about one response function; the four traditions are parameter regimes or pole types. | T1 | `established` mathematics |
| `whittaker-decomposition` | A source-free EM field can be expressed by two scalar potentials. | Exact TE/TM representation; a powerful calculational decomposition. | T1 | `established` mathematics |
| `light-scalar-field` | A new light scalar couples to EM or matter. | Well-motivated dark-sector physics (axion-like couplings). | T1 constraints | No detection; tightly constrained |
| `longitudinal-vacuum` | Vacuum supports longitudinal/scalar EM waves. | A Proca mass or Lorentz violation gives a longitudinal mode. | T1 constraints | No evidence; \(m_\gamma<10^{-18}\) eV/\(c^2\) |
| `tesla-non-hertzian` | Tesla used non-Hertzian earth/resonant transmission. | Near-field resonant coupling and the Earth-ionosphere cavity are real. | T2/T4 | Engineering core `supported`; scalar interpretation `unsupported` |
| `stargate-rv` | Stargate demonstrated anomalous cognition. | A funded program reported statistical anomalies. | T4 | `contested` / no reliable evidence under controls |
| `kautz-thoughts` | A neural scalar-field channel encodes thought content; a blinded decoder recovers it above chance. | Neural activity has electromagnetic correlates; a scalar channel is a testable extension with a defined coupling and decoder. | T6 | `unsubstantiated` (T6); restated as a testable channel, status unchanged |
| `zero-point-extraction` | Vacuum energy can be extracted as net work. | Casimir and Lamb effects are real. | T1/T5 | Vacuum energy `established`; extraction `unsupported` |
| `electrogravitics` | Asymmetric capacitors produce gravity-like thrust. | Ion wind produces real thrust. | T1/T5 | Conventional ion wind; no antigravity |
| `kozyrev-causal-mechanics` | Time's pattern/density is a physical pseudo-scalar causal agent; rotation couples to it. | A parity-odd scalar coupled to rotation and entropy is coherent and testable; the laboratory effect has been tested and not found. | T0/T1/T4/T5 | `no reliable evidence`; primary effect falsified; reconstruction only |
<!-- END GENERATED: taxonomy.matrix -->
