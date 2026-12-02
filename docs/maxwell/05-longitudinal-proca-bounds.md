# Longitudinal modes: Proca mass, modern bounds, and the scalar claims

The two-scalar representation is exact, and it still leaves two polarizations.
The only clean route to a third vacuum polarization is a mass term. This page
shows why, and what the modern bound does to the scalar claims.

## Why a massless vector has no longitudinal mode

A massless spin-1 field has two helicity states, \(\pm1\). A longitudinal
polarization would have helicity 0 and would require the electric field to be
parallel to the wavevector, \(\mathbf E\parallel\mathbf k\). In vacuum,
Gauss's law gives

\[
\nabla\cdot\mathbf E=0,
\]

so a plane wave has \(\mathbf k\cdot\mathbf E=0\). The longitudinal
polarization is absent. A medium can support longitudinal modes — plasma
oscillations, for example — but that is a medium effect, not a new vacuum
channel.

## The Proca mass

A massive spin-1 field adds a mass term:

\[
\mathcal L=-\frac14F_{\mu\nu}F^{\mu\nu}
+\frac12\left(\frac{m_\gamma c}{\hbar}\right)^2A_\mu A^\mu.
\]

The field equation is

\[
\partial_\mu F^{\mu\nu}
+\left(\frac{m_\gamma c}{\hbar}\right)^2A^\nu=0.
\]

Taking the divergence and using
\(\partial_\nu\partial_\mu F^{\mu\nu}=0\) gives

\[
\left(\frac{m_\gamma c}{\hbar}\right)^2\partial_\nu A^\nu=0.
\]

For \(m_\gamma\neq0\), the Lorenz condition \(\partial_\mu A^\mu=0\) is
mandatory. Gauge invariance is broken, and the field has three polarizations:
two transverse and one longitudinal.

## Dispersion and the longitudinal weight

The plane-wave dispersion is

\[
\omega^2=c^2k^2+\left(\frac{m_\gamma c^2}{\hbar}\right)^2
=c^2k^2+\omega_0^2,
\qquad
\omega_0=\frac{m_\gamma c^2}{\hbar}.
\]

There is a cutoff at \(\omega=\omega_0\). The group velocity is below \(c\):

\[
v_g=\frac{d\omega}{dk}
=\frac{c^2k}{\omega}<c.
\]

The [Proca animation](../lab/proca-longitudinal.md) and
[diagram](../figures/proca_dispersion.png) define the dimensionless
longitudinal weight; the Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/proca_dispersion.py)
is on GitHub:

\[
\left(\frac{\omega_0}{\omega}\right)^2,
\]

which vanishes in the massless limit and approaches one at the cutoff. It is a
model diagnostic — a longitudinal projector weight — not a universal ratio of
measured field amplitudes; the actual longitudinal/transverse mix depends on
the source and the boundary conditions.

## The modern bound

The Particle Data Group benchmark is

\[
m_\gamma<1\times10^{-18}\ \mathrm{eV}/c^2.
\]

A 100 MHz longitudinal vacuum mode would require

\[
m_\gamma\approx\frac{\hbar\omega}{c^2}
\approx4.1\times10^{-7}\ \mathrm{eV}/c^2,
\]

about \(4.1\times10^{11}\) times the bound. A cavity or beam experiment at that
frequency is therefore an exclusion measurement, not a plausible discovery
search. The protocol is
[the longitudinal-mode null test](../experiments/longitudinal-mode-null-test.md).

![Proca dispersion and the mass required for a 100 MHz longitudinal mode](../figures/proca_dispersion.png#only-light)
![Proca dispersion and the mass required for a 100 MHz longitudinal mode](../figures/proca_dispersion-dark.png#only-dark)

*The dispersion and the mass required for a longitudinal mode at a given
frequency. The curve is a model constraint, not a detection; the massless
limit has no longitudinal mode.*

## Scalar potential, longitudinal mode, and scalar field

The word "scalar" appears in several distinct roles:

| Usage | What it is | Status here |
|---|---|---|
| Scalar potential \(\phi\) | Time component of \(A^\mu\); gauge dependent | Not an independent mode |
| Whittaker's \(F,G\) | Hertz scalars generating the transverse field | Exact representation; no third mode |
| Proca longitudinal mode | Third polarization of a massive vector | Requires \(m_\gamma\neq0\); bounded |
| Light scalar field | Separate spin-0 field with its own coupling | A different model; constrained separately |

Conflating these is the central ambiguity in popular scalar-wave claims. The
first two describe the same two transverse polarizations. The last two are
genuine additional degrees of freedom, but they need a mass term or a new
field, and they are constrained by experiment. The canonical table is in
[the glossary](../study/glossary.md#four-meanings-of-scalar).

## Near fields are not longitudinal radiation

A Hertzian dipole has a radial electric field \(E_r\sim1/r^3\) and \(1/r^2\)
in the near zone. That component is reactive: it stores and exchanges energy
but carries no net time-averaged power to infinity. Only the transverse
\(1/r\) term radiates. The radial component is sometimes called
"longitudinal" in a loose geometric sense, but it is not a propagating
longitudinal vacuum mode. See the
[near/far animation](../lab/near-far-dipole.md),
[Whittaker's two potentials](../essays/0001-whittaker-two-potentials.md), the
[near-field figure](../figures/near_far_field.png), and the Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/near_far_field.py).

## Tesla, Stargate, and what the bound does not decide

Tesla's engineering core is real: high-\(Q\) resonant coupling, near-field
power transfer, ground return, and the Earth–ionosphere cavity. What is not
supported is a new scalar or superluminal channel, or over-unity efficiency.
The historical thread is on [the Tesla thread](06-the-tesla-thread.md); the
attribution history is on
[the lineage page](07-tesla-stargate-scalar-lineage.md); the engineering case is
on [the Tesla case](../tesla/index.md).

Two Stargate program plans list vector/scalar potentials as candidate
transmission mechanisms, and a program-adjacent memo summarizes scalar-wave
claims while saying their existence is not proven. No document in the item
states the full Kautz thought-scalar thesis. The physics constraints above apply
to any such mechanism; the documentary counts are on the
[lineage page](07-tesla-stargate-scalar-lineage.md) and
[the document triage](../essays/0003-stargate-scalar-thought.md). The cleaned
channel is our reconstruction and remains `unsubstantiated`; Stargate is the
best-supported organizing hypothesis, not a validated mechanism.

## What would change the assessment

- A replicated cavity or beam detection of a longitudinal vacuum mode at a
  frequency implying a photon mass above the current bound, with systematics
  excluded.
- A detected light scalar coupling with a specified mass and coupling strength.
- A primary Stargate document that states the mechanism, plus a replicated
  blinded effect with a measured field correlate.

None of these has been demonstrated.

## Numerical checks

```bash
uv run python -m sims.proca_dispersion --quick --no-plot
uv run python -m sims.te_tm_decomposition --check --quick --no-plot
uv run python -m sims.near_far_field --quick --no-plot
```

The tests cover the massless limit, the cutoff, the group velocity, the
required mass at 100 MHz, the longitudinal weight, and the near/far-field
power separation. See
[`tests/test_sims_proca.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/tests/test_sims_proca.py),
[`tests/test_sims_te_tm.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/tests/test_sims_te_tm.py), and
[`tests/test_sims_near_far.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/tests/test_sims_near_far.py).

> **Interactive:** [Proca longitudinal-mode lab](../lab/proca-longitudinal.md)
> and [near/far dipole lab](../lab/near-far-dipole.md) — model diagnostics, not
> measurements.

## Assessment

| Question | Assessment |
|---|---|
| Does a massless photon have a longitudinal vacuum mode? | No. |
| Does a Proca mass add one? | Yes; it is constrained by the photon-mass bound. |
| Is a 100 MHz longitudinal mode plausible? | No; it needs a mass about \(4.1\times10^{11}\) times the bound. |
| Is the near-field \(E_r\) a longitudinal radiation mode? | No; it is reactive and does not radiate. |
| Do Tesla or Stargate documents demonstrate a scalar channel? | No; the engineering and documentary claims are separate from the physics. |

A replicated longitudinal vacuum mode above the current mass bound, or a
replicated light-scalar coupling, would upgrade
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum) or
[`light-scalar-field`](../claims/taxonomy.md#light-scalar-field). A primary
document plus a replicated field correlate would upgrade
[`stargate-scalar-thought`](../claims/taxonomy.md#stargate-scalar-thought).

## What this unlocks

Part I has established the boundary: the equations permit many applications,
but a third vacuum polarization needs a mass that the bound excludes. Part II
turns to the claims that crossed that boundary, beginning with Tesla.

## References

- A. Proca, "Sur la théorie ondulatoire des électrons positifs et négatifs,"
  *Journal de Physique et le Radium* 7 (1936), 347–353.
  [doi:10.1051/jphysrad:0193600707034700](https://doi.org/10.1051/jphysrad:0193600707034700)
- Particle Data Group, *Review of Particle Physics 2025: Photon*.
  [pdg.lbl.gov](https://pdg.lbl.gov/2025/listings/rpp2025-list-photon.pdf)
- A. S. Goldhaber and M. M. Nieto, "Photon and Graviton Mass Limits,"
  *Reviews of Modern Physics* 82 (2010), 939–979.
  [doi:10.1103/RevModPhys.82.939](https://doi.org/10.1103/RevModPhys.82.939)
- [Whittaker's two scalars](04-whittaker-two-scalars.md) ·
  [Maxwell to scalar physics: overview](index.md)
