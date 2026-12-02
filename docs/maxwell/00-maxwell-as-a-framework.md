# The equations are a framework, not an application

**Claims touched:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition),
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum),
[`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian)

**Evidence tier:** T1 for the derivations and the regime limits; T0/T5 for the
historical sources on [the Tesla thread](06-the-tesla-thread.md).

**Status:** established mathematics and constraints. This page adds no physical
mode and no new claim.

## The distinction

Maxwell's equations are usually taught as a machine for computing waves. Write
the four equations, substitute a plane wave, recover the speed of light. That is
one application of the equations. It is not the equations.

The equations constrain how electric and magnetic fields behave. They do not,
by themselves, say what matter is present, what drives the field, what the
boundaries are, which gauge represents the potentials, or which terms are small
enough to drop. Those are choices. Different choices produce electrostatics,
circuit theory, antenna near fields, cavity modes, and radiation, all from the
same four equations. The equations are the constraint; the application is the
choice.

This is the distinction that gets lost in arguments about "scalar waves." A
claim that Maxwell's equations forbid a scalar wave is usually shorthand for a
much narrower statement: in vacuum, with no sources, for a massless field, the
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
change the particle content. A different application can be mathematically
exact and physically important without being a new force.

## The textbook slice

The modern textbook treatment fixes a particular set of choices: vacuum,
source-free, time-harmonic, transverse plane waves, far field, and usually the
Lorenz gauge.
That slice is extraordinarily successful. It produced radio, radar, and much of
optics. It became canonical for reasons that are partly mathematical and partly
historical: Hertz's 1887 experiments, Marconi's 1901 transatlantic transmission,
and the engineering value of a clean radiation problem.

But it is a slice. The same equations describe the reactive near field of an
antenna, the quasi-static limit of a circuit, the standing modes of a cavity,
and the response of a plasma. Those are not lesser applications. They are other
problems, with different boundary conditions and different small parameters.
The textbook is not wrong; it is narrow.

## The same equations in six regimes

The table below is the practical content of "the equations can be applied in
other ways." Each row is a limiting case of the same system, obtained by
choosing a scale and dropping the terms that are small at that scale.

| Regime | Condition | What survives | What is dropped | What it explains | Where it breaks |
|---|---|---|---|---|---|
| Electrostatic and magnetostatic | \(\partial_t \to 0\) | Coulomb and Biot-Savart fields | retardation and radiation | static charges and currents | when propagation time matters |
| Quasi-static and lumped | \(L \ll \lambda\) | Kirchhoff's laws, inductive coupling | displacement current in conductors, retardation | circuits, transformers, the Tesla coil drive | when the structure is a significant fraction of a wavelength |
| Near field and reactive | \(kr \ll 1\) | \(1/r^3\) and \(1/r^2\) terms | the transverse \(1/r\) radiation term | wireless power, inductive coupling, antenna loading | with distance, where the reactive field falls away |
| Radiation and far field | \(kr \gg 1\) | the transverse \(1/r\) terms | the near-zone terms | radio, optics, radar | in the near zone, where the dropped terms dominate |
| Cavity and waveguide | boundary-confined | discrete standing modes | the continuous free-space spectrum | Schumann resonances, microwave cavities, waveguides | with losses and finite conductivity |
| Medium longitudinal | a responsive medium | collective oscillations | the vacuum dispersion relation | plasma oscillations, sound-like modes in a medium | it is a medium effect, not a vacuum mode |

The quasi-static row is the one that matters most for Tesla. A coil driven at a
frequency whose wavelength is much larger than the coil is a circuit problem;
the displacement current in the conductor is negligible, and the field is
computed from currents and induced voltages. As the frequency rises, or the
structure grows, the approximation fails and the full retarded problem returns.
Tesla's high-frequency coils sit precisely at the boundary where the circuit
picture becomes insufficient.

The near-field row is the other half. A small coil pair couples through a
reactive field that falls roughly as \(1/r^3\) in the quasi-static limit. That
is ordinary Maxwell. It is also why a strong near-field demonstration is not
evidence of a propagating longitudinal mode: the field is large because it is
reactive, not because it is a new radiation channel.

## What the freedom does not buy

The choices above change the problem, not the particle content. In a massless
vacuum theory the propagating degrees of freedom are the two transverse
polarizations. A gauge transformation changes the potentials and leaves the
fields alone; it does not create a third mode. A plasma or a waveguide can
support a longitudinal collective mode, but that mode lives in the medium or
the boundary, not in the vacuum.

The only clean route to a propagating longitudinal vacuum mode is a mass term.
The Proca mass gives the field a third polarization and breaks gauge invariance.
The photon-mass bound then does the rest: a 100 MHz longitudinal vacuum mode
would require a mass near \(4.1 \times 10^{-7}\) eV/\(c^2\), about eleven orders
of magnitude above the bound of \(10^{-18}\) eV/\(c^2\). That calculation is on
[page 5](05-longitudinal-proca-bounds.md). Nothing on this page weakens it.

## Why the confusion persists

Both slogans are too short. "Maxwell's equations forbid scalar waves" is
shorthand for "Maxwell's equations, in vacuum, with no sources, for a massless
field, forbid a propagating longitudinal mode." Drop any of those conditions
and the shorthand is false. "Maxwell's equations allow scalar waves" is true
only if "scalar wave" means a scalar potential, a cavity mode, a near field, or
a medium mode. It is false if it means a third massless vacuum polarization.

The argument is therefore not about whether the equations are permissive. It is
about which object is being claimed. A scalar potential is a representation. A
Whittaker scalar is a representation. A cavity mode is a boundary solution. A
plasma oscillation is a medium mode. A Proca longitudinal mode is a new degree
of freedom, and it is the one the bound excludes. The four meanings are separated
in [the glossary](../study/glossary.md#four-meanings-of-scalar). The historical
route from "auxiliary" to "suppressed" is on
[page 7](07-tesla-stargate-scalar-lineage.md).

## Maxwell's own method

Maxwell did not begin with the four equations. He began with a mechanical
picture of a medium. The 1865 paper says so directly: the theory assumes
"matter in motion" in the space around bodies. The full passage is on
[page 1](01-maxwell-1865-to-treatise.md).

The medium was later discarded. The equations and the potentials survived. That
is the same distinction in historical form: the model was disposable, the
framework was not. Maxwell built a picture, used it to derive the equations, and
the equations outlived the picture. The framework/application distinction is as
old as the theory.

The bottom line is blunt: the equations do not tell you which application you
are in. The boundary conditions, the source model, and the scale do. That is why
the same mathematics can describe a radio link, a transformer, and a cavity, and
why none of those descriptions is a new force.

## See it in the lab

The lab makes the choices visible without changing the equations:

- [Gauge invariance](../lab/gauge-invariance.md) — two potential
  representatives, one physical field.
- [Near and far dipole](../lab/near-far-dipole.md) — the \(1/r^3\), \(1/r^2\),
  and \(1/r\) regimes and the radiating term.
- [Tesla resonator](../lab/tesla-resonator.md) — coupled tanks in the
  quasi-static limit; efficiency falls with distance and no gain appears.
- [Schumann cavity](../lab/schumann-cavity.md) — a boundary-confined mode with
  an ideal 10.6 Hz fundamental and an observed 7.8 Hz line.

## Source versus assessment

| The source says | The editor assesses |
|---|---|
| Maxwell's 1865 paper presents a mechanical medium. | T0; the field content survives without the medium. |
| The modern four equations are usually written in vacuum form. | T1; they are one case of the full system with constitutive relations. |
| Circuit theory neglects retardation and displacement current. | T1; it is a controlled approximation, valid when the structure is small compared with the wavelength. |
| Tesla's earth-resonance programme used quasi-static, near-field, and cavity physics. | T0/T5; those are ordinary Maxwell applications. The strong non-Hertzian reading needs its own evidence. |

## What this page does not claim

- No new force, mode, or polarization.
- No claim that the textbook treatment is wrong.
- No claim that every application is equally efficient or equally useful.
- No claim that the Heaviside–Hertz reformulation suppressed a scalar field.
- No claim that Tesla's hardware worked as advertised. The historical thread is
  on [page 6](06-the-tesla-thread.md); the physics verdict is on
  [page 5](05-longitudinal-proca-bounds.md).

## References

- [Maxwell's 1865 equations and the 1873 Treatise](01-maxwell-1865-to-treatise.md)
- [Heaviside, Hertz, and the four equations](02-heaviside-hertz-four-equations.md)
- [Potentials, gauge freedom, and physical degrees of freedom](03-potentials-and-gauge.md)
- [Whittaker's two scalars](04-whittaker-two-scalars.md)
- [Longitudinal modes and Proca mass](05-longitudinal-proca-bounds.md)
- [The Tesla thread](06-the-tesla-thread.md)
- [The scalar-potential lineage](07-tesla-stargate-scalar-lineage.md)
- [Annotated bibliography](../bibliography/bibliography.md)
