# Electromagnetism: machine-checked mode algebra

The host Lean package proves the finite-dimensional mode algebra behind the
Maxwell-to-scalar derivation chain. The continuum statements are the standard
pointwise extension; they are not claimed as a full PDE formalization. The mode
algebra constrains the vacuum; it does not choose the application. For that
distinction, see [the framework page](../maxwell/00-maxwell-as-a-framework.md).

## Gauge invariance

`ScalarPhysics.EM.Gauge.gauge_invariance` proves that the plane-wave shift
\(A\mapsto A+\lambda k\), \(\varphi\mapsto\varphi+\lambda\omega\) leaves the
electric and magnetic mode vectors unchanged. This is the algebraic core of
gauge freedom.

## Longitudinal parts are pure gauge

`ScalarPhysics.Convergence.LongitudinalGauge.longitudinal_part_is_gauge` proves
that the piece of a plane-wave vector potential along \(k\) is removable by a
gauge shift. With \(c=(k\cdot A)/(k\cdot k)\), replacing \(A\) by
\(A-c\,k\) and \(\varphi\) by \(\varphi-c\,\omega\) leaves \(E\) and \(B\)
unchanged, and the new \(A\) satisfies \(k\cdot A=0\). The longitudinal
component of the standard potential therefore cannot supply an independent
third mode. This is the finite-dimensional Helmholtz removal; the continuum
statement is the pointwise extension.

## Whittaker and TE/TM

`ScalarPhysics.EM.Whittaker` defines the two Hertz/TE-TM basis vectors

\[
e_F=k^2\hat z-k_z k,
\qquad
e_G=-\omega\,(k\times\hat z),
\]

and proves that both are transverse to \(k\) and orthogonal to each other.
`ScalarPhysics.EM.Polarization.finrank_transverse` proves that for nonzero
\(k\) the plane \(k\cdot E=0\) has dimension two. This is a
representation of the two transverse polarizations, not a third propagating
scalar mode.

## Proca

`ScalarPhysics.EM.Proca` proves:

- the contraction identity \(k\cdot[(k^2-m^2)A-k(k\cdot A)]=-m^2(k\cdot A)\);
- a nonzero massive mode satisfies \(k\cdot A=0\) and \(k^2=m^2\);
- the massless equation is invariant under \(A\mapsto A+\lambda k\).

The physical photon-mass bound remains an empirical constraint; the Lean
theorems do not assert that the photon is massive or massless.

## What is not formalized

The full continuum Helmholtz decomposition, the existence of Whittaker
potentials for an arbitrary source-free field, Larmor power, and the near/far
asymptotics are not fully formalized. The new symbolic certificate
`proofs/scalar_sector.py` proves the plane-wave rank-two reconstruction and the
null-wave invariant vanishing; the continuum existence theorem remains the open
gap G6. The Lean layer covers the mode algebra; the numerical and symbolic
certificates cover the rest of the plane-wave classification.
