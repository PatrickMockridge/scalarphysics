# The equations are a framework, not an application

Maxwell's equations are usually taught as a machine for computing waves: write
the four equations, substitute a plane wave, recover the speed of light. That is
one application of the equations. It is not the equations.

## The distinction

The equations constrain how electric and magnetic fields behave. They do not, by
themselves, say what matter is present, what drives the field, what the
boundaries are, which gauge represents the potentials, or which terms are small
enough to drop. Those are choices. Different choices produce electrostatics,
circuit theory, antenna near fields, cavity modes, and radiation, all from the
same four equations.

This is the distinction that gets lost in arguments about "scalar waves." A
claim that Maxwell's equations forbid a scalar wave is usually shorthand for a
narrower statement: in vacuum, with no sources, for a massless field, the
propagating mode is transverse. That statement is true. It is not the whole
content of the equations, and it is not the only way to apply them.

## Six choices every application makes

| Choice | What it fixes | What stays invariant | Example |
|---|---|---|---|
| Constitutive relations | how matter responds to fields | the field equations | vacuum, conductor, plasma, dielectric |
| Gauge | how the potentials represent the field | \(\mathbf E\) and \(\mathbf B\) | Coulomb gauge versus Lorenz gauge |
| Source model | what drives the field | the field equations | oscillating dipole, coil, lightning stroke |
| Boundary and environment | which solutions survive | the field equations | free space, ground plane, Earth-ionosphere cavity |
| Regime | which terms are negligible | the leading-order physics | quasi-static, near-field, radiation |
| Solution basis | the natural coordinates | the physical field | plane waves, spherical harmonics, cavity modes |

None of these choices adds a polarization to a massless spin-1 field. The
freedom is real, but it is the freedom to choose a problem, not the freedom to
change the particle content.

## A slice, not the whole theory

The modern textbook treatment fixes a particular set of choices: vacuum,
source-free, time-harmonic, transverse plane waves, far field, and usually the
Lorenz gauge. That slice produced radio, radar, and much of optics, and it became
canonical for reasons that are partly mathematical and partly historical:
Hertz's 1887 experiments, Marconi's 1901 transatlantic transmission, and the
engineering value of a clean radiation problem.

But it is a slice. The same equations describe the reactive near field of an
antenna, the quasi-static limit of a circuit, the standing modes of a cavity,
and the response of a plasma. Those are other problems, with different boundary
conditions and different small parameters. The textbook is not wrong; it is
narrow.

## The same equations in six regimes

Each row is a limiting case of the same system, obtained by choosing a scale and
dropping the terms that are small at that scale.

| Regime | Condition | What survives | What is dropped | What it explains | Where it breaks |
|---|---|---|---|---|---|
| Electrostatic and magnetostatic | \(\partial_t \to 0\) | Coulomb and Biot-Savart fields | retardation and radiation | static charges and currents | when propagation time matters |
| Quasi-static and lumped | \(L \ll \lambda\) | Kirchhoff's laws, inductive coupling | displacement current in conductors, retardation | circuits, transformers, the Tesla coil drive | when the structure is a significant fraction of a wavelength |
| Near field and reactive | \(kr \ll 1\) | \(1/r^3\) and \(1/r^2\) terms | the transverse \(1/r\) radiation term | wireless power, inductive coupling, antenna loading | with distance, where the reactive field falls away |
| Radiation and far field | \(kr \gg 1\) | the transverse \(1/r\) terms | the near-zone terms | radio, optics, radar | in the near zone, where the dropped terms dominate |
| Cavity and waveguide | boundary-confined | discrete standing modes | the continuous free-space spectrum | Schumann resonances, microwave cavities, waveguides | with losses and finite conductivity |
| Medium longitudinal | a responsive medium | collective oscillations | the vacuum dispersion relation | plasma oscillations, sound-like modes in a medium | it is a medium effect, not a vacuum mode |

The quasi-static row matters most for Tesla. A coil driven at a frequency whose
wavelength is much larger than the coil is a circuit problem; the displacement
current in the conductor is negligible, and the field is computed from currents
and induced voltages. As the frequency rises, or the structure grows, the
approximation fails and the full retarded problem returns. Tesla's high-frequency
coils sit precisely at that boundary.

The near-field row is the other half. A small coil pair couples through a
reactive field that falls roughly as \(1/r^3\) in the quasi-static limit. That is
ordinary Maxwell, and it is why a strong near-field demonstration is not evidence
of a propagating longitudinal mode: the field is large because it is reactive,
not because it is a new radiation channel.

## What the freedom does not buy

The choices above change the problem, not the particle content. In a massless
vacuum theory the propagating degrees of freedom are the two transverse
polarizations. A gauge transformation changes the potentials and leaves the
fields alone; it does not create a third mode. A plasma or a waveguide can
support a longitudinal collective mode, but that mode lives in the medium or the
boundary, not in the vacuum.

The only clean route to a propagating longitudinal vacuum mode is a mass term.
The Proca mass gives the field a third polarization and breaks gauge invariance.
The photon-mass bound then does the rest. The calculation is on
[the Proca page](05-longitudinal-proca-bounds.md); nothing on this page weakens
it. The invariant-content classification of the four scalar objects is on
[the scalar sector](../study/scalar-sector.md).

## Why the confusion persists

Both slogans are too short. "Maxwell's equations forbid scalar waves" is
shorthand for "Maxwell's equations, in vacuum, with no sources, for a massless
field, forbid a propagating longitudinal mode." Drop any of those conditions and
the shorthand is false. "Maxwell's equations allow scalar waves" is true only if
"scalar wave" means a scalar potential, a cavity mode, a near field, or a medium
mode. It is false if it means a third massless vacuum polarization.

The argument is therefore not about whether the equations are permissive. It is
about which object is being claimed. A scalar potential is a gauge component
with zero invariant content for a null wave (C1). A Whittaker scalar is a
rank-two representation (C2). A cavity mode is a boundary solution. A plasma
oscillation is a medium mode. A Proca longitudinal mode is a new degree of
freedom (C3), and it is the one the bound excludes. The classification theorem
is [the scalar sector](../study/scalar-sector.md); the glossary table is
[the glossary](../study/glossary.md#four-meanings-of-scalar); the historical
route from "auxiliary" to "suppressed" is on
[the lineage page](07-tesla-stargate-scalar-lineage.md).

## See it in the lab

- [Gauge invariance](../lab/gauge-invariance.md): two potential
  representatives, one physical field.
- [Near and far dipole](../lab/near-far-dipole.md): the \(1/r^3\), \(1/r^2\),
  and \(1/r\) regimes.
- [Tesla resonator](../lab/tesla-resonator.md): coupled tanks in the
  quasi-static limit.
- [Schumann cavity](../lab/schumann-cavity.md): a boundary-confined mode.

## What this unlocks

The equations are a constraint, not a complete problem. The next page asks where
they came from, and why the historical Maxwell is not the four-equation Maxwell.
