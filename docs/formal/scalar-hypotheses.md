# Scalar hypotheses: what the formal layer can and cannot say

The scalar claims split into standard algebra, conditional extensions, and
claims with no definite field equation.

## Derivative coupling

`ScalarPhysics.Scalar.Coupling.derivative_coupling_no_force` proves that a
purely derivative coupling \(\tau\,(k\cdot J)\) vanishes for a conserved
current \(k\cdot J=0\). A massless scalar with only this coupling has no
static force. This is a no-go for one coupling class, not a proof that all
light scalars are unobservable.

## Longitudinal mode

The Proca results in [electromagnetism](electromagnetism.md) show that the
longitudinal mode is tied to a mass term. In the massless limit the
longitudinal polarization is gauge, not physical. A detected longitudinal
vacuum mode would therefore require a mass or a Lorentz-violating extension;
the current photon-mass bound is empirical.

## Cavity response

The `helmholtz-scalar-cavity` claim collects the exact-to-lumped condition, the
massive shift, the passive reflection bound, the two-mode efficiency bound, the
KMS detailed-balance ratio, and the pole-type classification. The passive
no-go is scoped to passive linear response and equilibrium; it is not a general
energy no-go. The KMS ratio is a Gibbs identity; the horizon KMS is a model
identification, not a theorem. The full statement is on
[the cavity response](../study/helmholtz-response.md).

## Tesla, zero-point extraction, and electrogravitics

The Tesla claim has `N` certificates for the ideal LC normal modes, the
Schumann formula, and the passive efficiency bound. The Stargate claims have
`N` certificates for the exact binomial null and the Friis link budget; the
Friis \(1/d^2\) scaling also has a Lean proof
(`ScalarPhysics.Scalar.Signal.link_power_double_distance`, `F`). These are
numerical or algebraic checks, not measurements.

The integration layer adds three finite statements about the near-tower anchor:

- `ScalarPhysics.Integration.TeslaTransfer.ground_voltage_double_distance`
  (`F`) proves that doubling range quarters the quasi-static ground-return
  voltage;
- `ScalarPhysics.Integration.TeslaTransfer.two_mode_efficiency_le_one`
  (`F-CANDIDATE`) proves that the normalized two-mode transfer is bounded by
  one; this is not the same quantity as the \(1/(1+k)\) passive certificate;
- `ScalarPhysics.Integration.Sectors.sector_form_zero_coupling_additive`
  (`F-CANDIDATE`) records that the Maxwell and scalar quadratic forms separate
  at zero coupling.

These are finite algebra and standard electrostatics. They do not formalize the
continuum boundary-value problem and do not validate the Wardenclyffe claim. See
[the convergence integration section](../convergence.md#the-positive-complement-one-ansatz-three-sectors).

Zero-point extraction now has a Lean-proved two-level passive no-work lemma
(`ScalarPhysics.Scalar.Thermo.passive_no_work`, `F-CANDIDATE`) and the scoped
passive reflection bound in the `helmholtz-scalar-cavity` claim. The latter is
not a general thermodynamic theorem; the extraction claim remains unsupported.
Electrogravitics is still `NONE` in the host registry: the ion-wind model is not
yet a Lean theorem. The proof registry does not invent a theorem for a claim
that has no definite equation.

## Kautz and thought-as-scalar

The literal slogan has no field equation, coupling, or encoding. Its registry
status remains `NONE` with the interpretive scope model: the slogan is not
formalizable as stated.

The cleaned channel is a separate reconstruction. Four `F-CANDIDATE`
conditional results formalize its audit core:

- `ScalarPhysics.Evidence.Bayes.posterior_eq_prior_of_constant_likelihood`:
  non-discriminating evidence leaves the posterior at the prior;
- `ScalarPhysics.Evidence.Bayes.posterior_odds_eq_prior_odds_mul_bayes_factor`:
  posterior odds equal prior odds times the Bayes factor;
- `ScalarPhysics.Evidence.Channel.zero_coupling_posterior_eq_prior`: at zero
  coupling the posterior over thoughts is the prior;
- `ScalarPhysics.Evidence.Channel.zero_coupling_no_decoder_beats_chance`: at
  zero coupling every deterministic decoder is at chance.

These are theorems about a finite audit model, not evidence that the channel
exists. The cleaned channel is our reconstruction, not the claimant's. See
[Stargate as the best-supported organizing hypothesis](../stargate/channel.md).
