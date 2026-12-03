# Nikolai Kozyrev: a beautiful model that contradicts itself

Nikolai Aleksandrovich Kozyrev (1908–1983) was a Pulkovo Observatory astronomer
known for observational work and for the "causal mechanics" or "theory of time"
he developed from the 1950s. The model is interesting because it is specific
enough to fail in public: it fixes a force law, a speed, and a list of
laboratory effects, and the numbers do not fit together.

## The claim

Kozyrev's linear model introduces a pseudo-scalar "course of time" \(c_2\), a
force pair, and an additional force along the axis of a rotating body:

\[
\Delta\Phi = +\,j\,\frac{u}{c_2}\,\lvert\Phi_0\rvert,
\qquad
\Delta R = -\,j\,\frac{u}{c_2}\,\lvert\Phi_0\rvert .
\]

He fitted \(c_2\approx700\pm50\) km/s from gyroscope and pendulum
observations. Later texts describe a variable "density" or "intensity" of time,
a claimed \(1/r\) influence, and an instantaneous, unshielded transmission that
does not carry momentum.

The model is overdetermined as physics: the five properties in C6 cannot all
hold at once, and Kozyrev supplied no field equation, gradient formula,
Lagrangian, or coupling for time density. Any scalar-field version is a
reconstruction by this repository, not Kozyrev's derivation. The conjunction
certificate is in
[`proofs/kozyrev_conjunction.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/kozyrev_conjunction.py).

## The arithmetic is the problem

Three numbers cannot all come from the same formula.

- The 1958 relation with the free factor \(\alpha=2\) gives \(c_2=700\) km/s.
- Using the fine-structure value instead gives about 2.5 km/s.
- The frequently quoted 2200 km/s is \(\alpha c\), a different normalization,
  not a second measurement.

The fitted speed also fixes a delay. At \(c_2=700\) km/s, a signal from 1 AU
takes 2.47 days, and one from Sirius takes about \(3.7\times10^3\) years. The
claimed instantaneous influence requires \(c_2=\infty\), which contradicts the
finite value used for the force law.

The claimed \(1/r\) radial influence conflicts with a static conservative field
in three dimensions: constant flux through a sphere gives \(1/r^2\). A \(1/r\)
force needs a different, non-conserved model, not the one used to fit the
laboratory data.

Two further rows complete the conjunction. A passive single-pole detector has
positive group delay \(2Q/\omega_0\) at resonance, so it cannot advance a
signal; a 2.47-day delay at 1 kHz needs \(Q\approx6.7\times10^8\). An internal
equal-and-opposite force pair cancels net momentum, so it cannot produce a net
force. A ratio-only observable is invariant under a simultaneous sign flip, so
the sign of \(c_2\) is not an observable. The five rows are the conditional
no-go C6 on [the scalar sector](../study/scalar-sector.md); the arithmetic is
in [the consistency demo](../lab/kozyrev-consistency.md).

## What the experiments show

Precision gyroscope-weighing experiments report null results at or below the
\(10^{-6}\) level, far below the claimed \(10^{-5}\): Faller et al. (1990),
Quinn & Picard (1990), Nitschke & Wilmarth (1990), Imanishi et al. (1991), and
Lörincz & Tajmar (2015).

The 1960 USSR Academy of Sciences commission found the theory lacking a clear
axiomatics, the laboratory precision inadequate, and Saturn's asymmetry absent;
Jupiter's apparent asymmetry was attributed to banding.

Frame dragging is real but not a rescue. At a laboratory rotor speed of 25 m/s,
the Lense–Thirring acceleration is equivalent to
\(\Delta m/m\sim4\times10^{-14}\), about \(2\times10^8\) times smaller than the
claimed \(10^{-5}\).

## What survives

The steelman that survives is narrower: a parity-odd scalar coupled to rotation
or entropy is a coherent hypothesis, and it has been tested and not found at the
claimed strength. That is a real physical idea. It is not the 1958 model, and it
does not inherit the model's evidential problems.

The overall claim is `no reliable evidence`, with the primary laboratory
effect falsified. The [consistency demo](../lab/kozyrev-consistency.md) lets you move
\(c_2\) and watch the delay and the contradictions change.

## Scope and attribution

- The 1958 monograph is *Causal or Asymmetrical Mechanics in Linear
  Approximation*; the 1967 JPRS/Zelmanov translation and the 1971 Zeman volume
  chapter are separate publications.
- "Kozyrev mirrors" are a later apparatus associated with V. P. Kaznacheyev,
  not Kozyrev's, and are outside the claim.
- Primary texts are link-only in this repository; see the claim ledger and the
  source catalog for locators.

## What this unlocks

Kozyrev supplies a specific model that fails on its own arithmetic. The next
step is the reception history: how Tesla's earth-current vocabulary and a
misreading of the Heaviside reformulation produced a scalar lineage, and what
the Stargate documents actually contain.

## Where to go next

- [C10 in the claim taxonomy](../claims/taxonomy.md#kozyrev-causal-mechanics)
- [The convergence: Kozyrev alongside Whittaker, Tesla, and Stargate](../convergence.md)
- [Kozyrev consistency demo](../lab/kozyrev-consistency.md)
- [Kozyrev torsion-balance protocol](../experiments/kozyrev-torsion-balance.md)
- [`claims/ledger/kozyrev-causal-mechanics.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/claims/ledger/kozyrev-causal-mechanics.yml)
- [`sources/catalog/kozyrev.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sources/catalog/kozyrev.yml)
