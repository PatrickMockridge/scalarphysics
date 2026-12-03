# The waterspout: a rotating electrolyte and the Lenz analogy

**Status of this page:** an exploratory model. It adds no claim ID, moves no
status, tier, qualifier, or component, and reports no measurement. The numbers
are conditional on the stated geometry and, where the scalar source is used, on
the A2 bridge.

## The picture

Drop a steel ball through a copper tube. The ball falls slowly; the tube warms.
The ball's motion drives eddy currents in the copper, the currents dissipate as
Joule heat, and the drag is the price. This is Lenz's law as a brake.

A waterspout looks like the fluid cousin. Seawater spins in a Rankine vortex;
centrifugal force pushes the heavier ions outward; charge separates; a static
electric field appears; the rotating charge makes a magnetic field. If the
electromagnetic field couples to gravity, the vortex might brake its own fall,
or lift itself.

The model asks the question one channel at a time. It separates the analogy
into three statements: the form of the law, the circuit that makes the law act,
and the magnitude that the waterspout can supply. The answer is a set of
numbers, not a verdict:

- The coherent-column ceiling is a \(0.64\ \mathrm{mV}\) sedimentation
  potential, a \(2.9\times10^{-15}\ \mathrm J\) electrostatic source, and
  \(a/g=2.4\times10^{-16}\).
- The realistic spray is suppressed by \(5\times10^{-19}\), because a spherical
  droplet is a spherical capacitor with no external field.
- The eddy-current channel is a null in Earth's uniform field; the copper tube
  has the return path that the vortex lacks.
- The frame-dragging channel is the only gravitational one. Unity needs
  \(J=1.3\times10^{29}\ \mathrm{kg\,m^2/s}\), a factor
  \(4.1\times10^{15}\) above the generous seawater value.

Each gap has a named knob. That is the useful result: the strongest version of
the idea, its ceiling, and the condition that would move it.

## The three channels

| Channel | What it does | Governing relation | Dimensionless number |
|---|---|---|---|
| Eddy-current braking | Slows a conductor with a return path; heats it | \(F=-kv\), \(k=\sigma B^2V\) | \(Rm=\mu_0\sigma vL\) |
| Centrifugal ion separation | Polarizes the electrolyte; static \(E\) | \(E_r=-(\Delta m^*/(2e))a_c\) | \(\Lambda_{\rm charge}=\Delta m^* v_{\max}^2/(4k_{\rm B}T)\) |
| Frame dragging | Couples rotation to spacetime | \(\Omega_{\rm LT}=GJ/(c^2r^3)\) | \(a/g\) |

Two lift ceilings sit below the channels. The waterspout's own field has zero
net force: the internal electrostatic stresses cancel. An external field or an
ion wind can produce thrust, but those are the conventional channels, not a
gravitational one.

## The model

### The vortex

The flow is a Rankine vortex:

\[
v_\phi(r)=
\begin{cases}
\Omega_c r, & r\le r_c,\\
\Omega_c r_c^2/r, & r>r_c.
\end{cases}
\]

The angular momentum and pressure deficit of a column of radius \(R\) and
height \(H\) are

\[
J=\pi\rho H\Omega_c r_c^2\left(R^2-\frac{r_c^2}{2}\right),
\qquad
\Delta p=\frac12\rho\Omega_c^2r_c^2\left(2-\frac{r_c^2}{R^2}\right).
\]

For the model's geometry, \(R=100\ \mathrm m\), \(H=1000\ \mathrm m\),
\(r_c=10\ \mathrm m\), \(\Omega_c=10\ \mathrm{s^{-1}}\), and
\(v_{\max}=100\ \mathrm{m/s}\). The air vortex has
\(J_{\rm air}=3.83\times10^{10}\ \mathrm{kg\,m^2/s}\) and
\(\Delta p_{\rm air}=1.22\times10^4\ \mathrm{Pa}\). A coherent seawater
column has \(J_{\rm sw}=3.20\times10^{13}\ \mathrm{kg\,m^2/s}\) and
\(\Delta p_{\rm sw}=1.02\times10^7\ \mathrm{Pa}\), about \(100\ \mathrm{atm}\).
That pressure is the mechanical reason the coherent column is a ceiling, not a
plausible waterspout.

### Eddy-current braking

The reference law is

\[
F=-kv,\qquad k=\sigma B^2V,\qquad v_t=\frac{mg}{k},\qquad
\tau=\frac{m}{k},\qquad \frac{dQ}{dt}=kv^2.
\]

The steel ball inside a copper tube has a closed current path. The tube is the
return path; the induced current circulates, the drag is continuous, and the
kinetic energy becomes Joule heat. The magnetic Reynolds number
\(Rm=\mu_0\sigma vL\) says whether the low-\(Rm\) lumped law is the right
description.

A waterspout in Earth's field has no return path. Earth's field is uniform over
\(100\ \mathrm m\); an isolated moving conductor separates charge until
\(\mathbf E=-\mathbf v\times\mathbf B\), the steady current vanishes, and the
continuous drag disappears. The model computes the closed-path upper bound and
flags the vortex null. The Lenz analogy is a circuit analogy, and the vortex
lacks the circuit.

The reference numbers make the regime difference explicit. A \(5\ \mathrm{mm}\)
copper ball at \(1\ \mathrm{m/s}\) has \(Rm=0.75\) at
\(L=0.01\ \mathrm m\), \(\tau=1.5\times10^{-4}\ \mathrm s\), and
\(v_t=1.5\times10^{-3}\ \mathrm{m/s}\). A \(0.1\ \mathrm m\) copper body at
\(1\ \mathrm{m/s}\) has \(Rm=7.5\), outside the low-\(Rm\) lumped law. Seawater
has \(Rm=5.0\times10^{-3}\) and \(\tau=1.0\times10^{11}\ \mathrm s\). The formal
terminal speed \(g\tau\approx10^{12}\ \mathrm{m/s}\) is outside the linear
regime; the bound is perturbative, not a prediction.

### Centrifugal ion separation

For a binary Na\(^+\)/Cl\(^-\) electrolyte with bulk charge neutrality
\(n_+=n_-=n\) and buoyant masses \(m_i^*\), the equilibrium condition is

\[
k_{\rm B}T\frac{d\ln n_i}{dr}=z_i eE_r+m_i^*\Omega^2r.
\]

Adding and subtracting the two species gives

\[
E_r=-\frac{\Delta m^*\Omega^2r}{2e},
\qquad
n(r)\propto\exp\!\left[\frac{(m_+^*+m_-^*)\Omega^2r^2}{4k_{\rm B}T}\right],
\]

with \(\Delta m^*=m_+^*-m_-^*\). For the Rankine profile, replace
\(\Omega^2r\) by the local centripetal acceleration \(v_\phi^2/r\). The
potential across the column is

\[
\Delta\phi=\frac{\Delta m^*\Omega_c^2r_c^2}{4e}
\left(2-\frac{r_c^2}{R^2}\right).
\]

The dimensionless parameters are

\[
\Lambda_{\rm charge}=\frac{\Delta m^*v_{\max}^2}{4k_{\rm B}T},
\qquad
\Lambda_{\rm density}=\frac{(m_+^*+m_-^*)v_{\max}^2}{4k_{\rm B}T}.
\]

For the generous bare-ion masses, \(\Lambda_{\rm charge}=1.25\times10^{-2}\)
and \(\Lambda_{\rm density}=5.86\times10^{-2}\). The density variation is a
few percent; the field is set by the mass difference.

The Poisson split matters. The **total** charge density sourcing the field in
vacuum is \(\rho_{\rm total}=\epsilon_0\nabla\cdot\mathbf E\). The mobile-ion
**free** charge density in the dielectric is
\(\rho_{\rm free}=\epsilon_r\epsilon_0\nabla\cdot\mathbf E\). In the core,

\[
\rho_{\rm free}=-\frac{\epsilon_r\epsilon_0\Delta m^*\Omega_c^2}{e},
\qquad
\rho_{\rm total}=-\frac{\epsilon_0\Delta m^*\Omega_c^2}{e}.
\]

The model reports magnitudes and states the sign convention: with
\(\Delta m^*=m_+^*-m_-^*\) and Na\(^+\) the cation, \(\Delta m^*<0\) and the
field is outward. Swapping the species order flips both signs.

For the generous column, the core field is
\(6.46\times10^{-5}\ \mathrm{V/m}\), the potential is
\(6.42\times10^{-4}\ \mathrm{V}\), the free charge density is
\(9.1\times10^{-15}\ \mathrm{C/m^3}\), and the total charge density is
\(1.1\times10^{-16}\ \mathrm{C/m^3}\). The fractional charge is
\(\lvert\rho_{\rm free}\rvert/(en)\approx9.5\times10^{-23}\), so local
neutrality is excellent. The Debye length is \(3.1\times10^{-10}\ \mathrm m\);
the field varies on \(r_c=10\ \mathrm m\gg\lambda_D\), so screening supports
the macroscopic field.

The self magnetic field of the rotating charge is small. A uniform-cylinder
upper bound gives \(5.7\times10^{-16}\ \mathrm T\); the piecewise Rankine
profile gives \(8.6\times10^{-18}\ \mathrm T\). Both are negligible against
Earth's \(5\times10^{-5}\ \mathrm T\). The electromagnetic field the mechanism
produces is electric, not magnetic.

### Coherence and spray

The coherent column is the ceiling. A real waterspout is mostly air with
seawater spray. A neutral spherical droplet with radial charge separation is a
spherical capacitor: the external field is zero by symmetry. The leading
external field needs non-spherical deformation; the aligned-dipole upper bound
is

\[
S_{\rm spray}=2f\left(\frac{a}{R}\right)^2
\left(\frac{\Omega_d}{\Omega}\right)^2,
\qquad
\Delta\phi_{\rm spray}=S_{\rm spray}\Delta\phi.
\]

For \(f=10^{-6}\), \(a=10^{-4}\ \mathrm m\), \(R=100\ \mathrm m\), and
\(\Omega_d=0.5\Omega\), \(S_{\rm spray}=5\times10^{-19}\) and
\(\Delta\phi_{\rm spray}=3.2\times10^{-22}\ \mathrm V\). The separation inside
each droplet is real; the external field is a coherence and shape effect. That
is what a connected column buys.

### Frame dragging and lift

The order-of-magnitude Lense–Thirring convention is the same as the Kozyrev
certificate:

\[
\Omega_{\rm LT}=\frac{GJ}{c^2r^3},
\qquad
a=\Omega_{\rm LT}v,
\qquad
\frac{a}{g}=\frac{GJv}{c^2r^3g}.
\]

The coefficient is convention-dependent and \(O(1)\); this is an
order-of-magnitude comparison. Using the total \(J\) at \(r_c\) is a generous
upper bound because most of the mass current lies outside the core. With the
generous seawater \(J\), \(a/g=2.4\times10^{-16}\). The air vortex gives
\(2.9\times10^{-19}\). Unity needs

\[
J_{\rm req}=\frac{gc^2r_c^3}{Gv_{\max}}
=1.3\times10^{29}\ \mathrm{kg\,m^2/s},
\]

an enhancement of \(4.1\times10^{15}\) over the generous seawater \(J\), or
\(3.4\times10^{18}\) over the air vortex.

The lift ceilings are separate. The self-field net force is zero. An external
field gives \(F=QE_{\rm ext}\); the charge is bounded by air breakdown,
\(Q_{\max}=4\pi\epsilon_0R^2E_{\rm break}\), with
\(E_{\rm break}\approx3\times10^6\ \mathrm{V/m}\). For \(R=100\ \mathrm m\),
\(Q_{\max}=3.3\ \mathrm C\); at \(E_{\rm ext}=10^5\ \mathrm{V/m}\) the lift
ratio is \(1.1\times10^{-6}\). The free sedimentation charge gives
\(9.1\times10^{-14}\). The ion-wind channel gives \(F=Id/\mu\); lifting the
full column needs \(I\approx6.3\times10^5\ \mathrm A\). These are the channels
the [electrogravitics dossier](../claims/taxonomy.md#electrogravitics) already
assesses.

## What the model returns

The four panels show the eddy-brake collapse, the sedimentation field, the
dimensionless hierarchy, and the frame-dragging ceiling.

![Waterspout model: eddy-brake collapse, sedimentation field, channel hierarchy, and frame-dragging ceiling](../figures/waterspout.png#only-light)
![Waterspout model (dark): eddy-brake collapse, sedimentation field, channel hierarchy, and frame-dragging ceiling](../figures/waterspout-dark.png#only-dark)

*Top left: the normalized eddy-brake velocity decay for the copper ball and the
seawater column, the same law on different clocks. Top right: the sedimentation
field against radius for the waterspout and the lab centrifuge. Bottom left:
the dimensionless ratios that separate the channels. Bottom right: the
frame-dragging ratio \(a/g\) against \(J\), with the air, seawater, and required
values marked. Model output, not a measurement.*

| Quantity | Coherent column | Spray |
|---|---:|---:|
| Core field | \(6.46\times10^{-5}\ \mathrm{V/m}\) | — |
| Sedimentation potential | \(6.42\times10^{-4}\ \mathrm V\) | \(3.2\times10^{-22}\ \mathrm V\) |
| Free charge density | \(9.1\times10^{-15}\ \mathrm{C/m^3}\) | — |
| Self field | \(5.7\times10^{-16}\ \mathrm T\) (upper) | — |
| \(a/g\) | \(2.4\times10^{-16}\) | — |
| Required \(J\) | \(1.3\times10^{29}\ \mathrm{kg\,m^2/s}\) | — |
| Electrostatic source | \(-2.9\times10^{-15}\ \mathrm J\) | — |

The eddy reference is separate: the copper ball has
\(\tau=1.5\times10^{-4}\ \mathrm s\) and \(Rm=0.75\) at \(1\ \mathrm{m/s}\),
while the seawater column has \(\tau=1.0\times10^{11}\ \mathrm s\) and
\(Rm=5.0\times10^{-3}\). The lift ceilings are also separate: the self-field
ratio is zero; the free-charge external ratio is \(9.1\times10^{-14}\); the
breakdown-charge ratio is \(1.1\times10^{-6}\); the ion-wind current for lift
is \(6.3\times10^5\ \mathrm A\).

The source is \(S=U_B-U_E\), with \(U_B=0\); the \(F^2\) volume integral is
\(4\mu_0S=-1.5\times10^{-20}\ \mathrm{T^2\,m^3}\). The exact core-volume
energy is \(2.9\times10^{-15}\ \mathrm J\); the uniform-field bound is
\(5.8\times10^{-15}\ \mathrm J\); the medium energy is
\(2.3\times10^{-13}\ \mathrm J\). The model reports the integral, not a
\(\varphi\) amplitude.

## What the waterspout teaches the scalar argument

**It is a medium polarization, not a vacuum mode.** The sedimentation field has
zero independent modes: it is slaved to the rotation, and it disappears when
the vortex stops. It is the zero-frequency companion of the
[scalar map's](scalar-sector.md#the-classification-table) "medium
longitudinal" row, which is a propagating collective mode. The distinction is
the scalar question in miniature: a longitudinal field is not automatically a
new vacuum object. The waterspout is the clean natural example of the static
case.

**It gives A2 a source.** If the light scalar exists and couples as
\((\varphi/\Lambda)F^2\), the waterspout is a known source. The model reports
\(S\), \(I_{F^2}\), the vacuum energy, and the medium energy. It does not
invent a \(\varphi\) amplitude: the A2 coupling \(\Lambda\) and the mass
\(\mu\) supply the normalization, and the static solution is symbolically
\(\varphi\sim S/(\Lambda\mu^2)\) for a massive scalar. The
[generous case](generous-case.md#the-hypothesis-ladder) makes A2 the central
bridge; this model turns it into a source calculation.

**It makes the electrogravitics question concrete.** The self-field cancels;
the external-field and ion-wind channels are conventional thrust; the
frame-dragging channel is the only gravitational one, with a ceiling of
\(2.4\times10^{-16}g\). The
[electrogravitics dossier](../claims/taxonomy.md#electrogravitics) already says
"conventional ion wind; no antigravity." The waterspout is a natural worked
example of that separation, not a new claim.

**The force counterpart is the electrogravitic U-tube.** The waterspout is a
medium response; the U-tube is a conventional electrostatic actuator plus a
coupling target. The next question is not another scalar mode but whether a new
force survives the nulls. See [the study](electrogravitic-utube.md) and
[Lab 13](../lab/electrogravitic-utube.md).

**The Lenz analogy is a circuit analogy.** The copper tube supplies a return
path; the waterspout does not. The form \(F=-kv\) is exact for the tube and the
closed-path upper bound; the magnitude is a different regime. The analogy
teaches what the vortex lacks, which is more useful than a false identity.

## The generous ceiling

Take the strongest configuration: a coherent seawater column, full bare-ion
separation, and the A2 light scalar. The model returns \(0.64\ \mathrm{mV}\),
\(2.9\times10^{-15}\ \mathrm J\), \(a/g=2.4\times10^{-16}\), and
\(J_{\rm req}=1.3\times10^{29}\ \mathrm{kg\,m^2/s}\). The realistic spray is
lower by \(5\times10^{-19}\), and the coherent column needs a
\(10^7\ \mathrm{Pa}\) pressure deficit. The ceiling is a calculation, not a
waterspout observation.

| Channel | Ceiling | Knob | What would close it |
|---|---|---|---|
| Eddy braking | \(Rm\sim1\) closed-path bound | return path or field gradient | a conducting loop or a non-uniform field |
| Separation | \(0.64\ \mathrm{mV}\) | coherence \(f\) and shape | a connected column or aligned deformation |
| Frame dragging | \(2.4\times10^{-16}g\) | \(J\) or a scalar coupling | \(J=1.3\times10^{29}\ \mathrm{kg\,m^2/s}\), or a \(4.1\times10^{15}\) enhancement |
| External lift | \(1.1\times10^{-6}\) at breakdown | charge and external field | \(Q=3.2\times10^6\ \mathrm C\), or \(E_{\rm ext}\sim10^{11}\ \mathrm{V/m}\) |
| Ion wind | \(6.3\times10^5\ \mathrm A\) | current | a \(6.3\times10^5\ \mathrm A\) current |

The electrostatic and ion-wind ceilings are the conventional ones. The
frame-dragging ceiling is the gravitational one, and the scalar coupling is the
only route to enhancement. The model's contribution is the number attached to
each route.

## Reproduce

```bash
uv run python -m sims.waterspout --quick
uv run pytest tests/test_sims_waterspout.py -q
make figures
```

The Python module is
[`sims/waterspout.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/waterspout.py);
the tests are
[`tests/test_sims_waterspout.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/tests/test_sims_waterspout.py);
the non-claim registry entry is
[`claims/exploration-registry.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/claims/exploration-registry.yml).

## What this does not show

!!! warning "Model, not measurement"
    This page reports a model calculation. It is not a measurement of a
    waterspout, a scalar field, or an antigravity effect. The field values are
    computed from the stated geometry and parameters; the static figure and the
    Python module are the reproducible reference.

The model does not resolve the buoyant-mass sign, the droplet deformation, the
matching of a vacuum scalar coupling to a macroscopic electrolyte, or the
exact \(O(1)\) frame-dragging coefficient. Those are the assumptions listed
with the equations, not hidden corrections.

## References

- L. D. Landau and E. M. Lifshitz, *Electrodynamics of Continuous Media*
  (eddy currents, sedimentation potential).
- J. D. Jackson, *Classical Electrodynamics* (fields of rotating charged
  bodies).
- J. Lense and H. Thirring, *Physikalische Zeitschrift* 19 (1918), 156
  (frame dragging).
- T. Bahder and C. Fazi, "Force on an Asymmetric Capacitor" (2003), as cited
  in the [electrogravitics dossier](../claims/taxonomy.md#electrogravitics).
- [The scalar sector](scalar-sector.md#the-classification-table),
  [the generous case](generous-case.md#the-hypothesis-ladder), and
  [the simulation review](../figures/simulations.md).
