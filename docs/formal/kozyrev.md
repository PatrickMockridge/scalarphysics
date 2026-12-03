# Kozyrev: the reconstructed linear model

This page records what the host Lean layer proves about the C10
reconstruction. It does not prove Kozyrev's empirical claims, and it does not
upgrade C10's `no reliable evidence` status.

The source supplies a pseudo-scalar \(c_2=dx/dt\), a force pair, and an
additional axial force of order \((u/c_2)F_0\). It does not supply a field
equation for "time density." Any scalar-field version is a reconstruction.

## Source arithmetic

`ScalarPhysics.Kozyrev.Arithmetic.weight_ratio_25_700000` proves
\(25/700000=1/28000\), matching the quoted pendulum ratio to about 2%.
`c2_alpha_two` proves the eq. (7) arithmetic with the free factor \(\alpha=2\).
The Python certificates record the inconsistencies: the \(8\) mg gyroscope
ratio is about \(2.5\) times \(u/c_2\), and the \(700\) km/s and \(2200\) km/s
values are incompatible.

## Proved in Lean

- `ScalarPhysics.Kozyrev.PseudoScalar.c2_parity`: reversing the spatial
  difference reverses \(c_2\).
- `ScalarPhysics.Kozyrev.PseudoScalar.mirror_covariance`: under
  \((u,c_2,j)\mapsto(-u,-c_2,-j)\), the ratio is invariant and the force
  flips with \(j\); the absolute pseudo-scalar sign is not observable in the
  product.
- `ScalarPhysics.Kozyrev.Force.force_pair_cancels`: the force pair sums to
  zero.
- `ScalarPhysics.Kozyrev.Force.newtonian_limit`: the additional force tends to
  zero as \(c_2\to\infty\).
- `ScalarPhysics.Kozyrev.TimeDensity.inverse_square_of_constant_flux`: a
  constant radial flux forces a \(1/r^2\) field.
- `ScalarPhysics.Kozyrev.TimeDensity.no_inverse_r_with_constant_flux`: a
  literal \(1/r\) radial field has non-constant flux unless the flux is zero.
- `ScalarPhysics.Kozyrev.TimeDensity.finite_speed_delay_pos` and
  `delay_zero_iff`: a finite \(c_2\) gives a positive delay.
- `ScalarPhysics.Kozyrev.Relativity.exists_boost_reverses_spacelike`: a
  spacelike signal admits a frame with reversed time order.
- `ScalarPhysics.Kozyrev.Relativity.energy_only_has_momentum_after_boost`: a
  zero-momentum, nonzero-energy state acquires momentum after a boost.

## What the no-gos mean

The results compose into one conditional no-go: a finite \(c_2\), an
instantaneous \(1/r\) influence, constant three-dimensional flux, a passive
single-pole detector, and a net internal force cannot all hold. The
conjunction certificate is in
[`proofs/kozyrev_conjunction.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/kozyrev_conjunction.py);
the classification is C6 on [the scalar sector](../study/scalar-sector.md).

The \(1/r\) result excludes a static conservative radial field with constant
flux in three dimensions. It does not exclude a non-conserved or non-3D model.
The Lorentz result applies to a signal; an acausal correlation is outside the
theorem. The energy-momentum result applies if the transferred energy is a
Lorentz four-vector; a non-four-vector construct is outside it.

## What is not proved

The gyroscope weight-change effect, the time-density field equation, the
planetary asymmetry, and the later astronomical claims are not proved. The
empirical record is in the [C10 dossier](../claims/taxonomy.md#kozyrev-causal-mechanics)
and the [Kozyrev overview](../kozyrev/index.md).
