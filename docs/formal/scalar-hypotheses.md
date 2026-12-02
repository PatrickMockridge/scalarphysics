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

## Tesla, zero-point extraction, and electrogravitics

The Tesla claim has `N` certificates for the ideal LC normal modes, the
Schumann formula, and the passive efficiency bound. The Stargate claims have
`N` certificates for the exact binomial null and the Friis link budget; the
Friis \(1/d^2\) scaling also has a Lean proof
(`ScalarPhysics.Scalar.Signal.link_power_double_distance`, `F`). These are
numerical or algebraic checks, not measurements.

Zero-point extraction now has a Lean-proved two-level passive no-work lemma
(`ScalarPhysics.Scalar.Thermo.passive_no_work`, `F-CANDIDATE`). It is a toy
model, not a general thermodynamic theorem; the extraction claim remains
unsupported. Electrogravitics is still `NONE` in the host registry: the
ion-wind model is not yet a Lean theorem. The proof registry does not invent a
theorem for a claim that has no definite equation.

## Kautz and thought-as-scalar

`kautz-thoughts` has no field equation, coupling, or encoding. Its registry
status is `NONE` with the interpretive scope model. It is not formalizable as
stated.
