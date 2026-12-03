# The electrogravitic U-tube: z, energy, and time

**Status of this page:** an exploratory model. It adds no claim ID, moves no
status, tier, qualifier, or component, and reports no measurement. The model
outputs are conditional on the stated geometry and on the declared liquid-metal
properties. The current `electrogravitics` assessment is **provisional and
revisable by evidence**; this page does not move it.

## The picture

Take a U-tube of liquid metal. Put one arm inside a vertical coaxial capacitor.
The liquid metal is the movable inner electrode — a conductor; the relative
permittivity \(\epsilon_r=2\) is the gap/liner, not the metal. The active-arm
level \(z\) is the vertical Cartesian coordinate; the other arm moves by
\(-z\). The height difference is \(2z\).

The gravitational potential is

\[
U_g(z)=\rho g A z^2.
\]

For a single vertical column the linear limit is \(U_g=Mgh\), the \(E=mgh\)
potential. The U-tube makes the potential harmonic, so the time coordinate
\(t\) gives a stable oscillator rather than a neutral or unstable column.

The model separates three layers:

- the conventional electrostatic actuator, which changes the liquid level;
- the standard GR mass-energy baseline, which adds a tiny weight;
- the broad electrogravitic coupling \(\kappa\), which is the open hypothesis.

The U-tube's support carries the device's total weight; the conventional
actuator changes the level, and the centre of mass shifts by only about
\(z^2/L\). The lift ledger is about the whole device mass, not the level shift.

## The conventional actuator

The capacitance of the active arm is \(C(z)=C_0+c z\), with

\[
c=\frac{dC}{dz}=\frac{2\pi\epsilon_0\epsilon_r}{\ln(b/a)}
\]

for a coaxial capacitor of inner radius \(a\) and outer radius \(b\). The
electrostatic energy and force at fixed voltage are

\[
U_E(z)=\tfrac12 C(z)V^2,
\qquad
F_E=\tfrac12 V^2 c.
\]

The equilibrium and the voltage required to shift the level are

\[
2\rho gA z_*=\tfrac12 V_*^2 c,
\qquad
z_*=\frac{V_*^2 c}{4\rho gA},
\qquad
V_*=\sqrt{\frac{4\rho gA z_*}{c}}.
\]

The damped equation of motion is

\[
M\ddot z=-2\rho gA z+\tfrac12 V^2c-\gamma\dot z,
\qquad
M=\rho A L,
\]

with natural frequency

\[
\omega_0=\sqrt{\frac{2g}{L}}.
\]

For the nominal geometry, \(A=10^{-4}\ \mathrm{m^2}\), \(L=0.2\ \mathrm m\),
\(a=5.64\ \mathrm{mm}\), \(b=11.3\ \mathrm{mm}\), \(\epsilon_r=2\), so
\(c=1.605\times10^{-10}\ \mathrm{F/m}\). With \(z_*=0.02\ \mathrm m\), the
Galinstan case is \(M=0.1288\ \mathrm{kg}\), \(V_*=56.1\ \mathrm{kV}\),
\(U_E=5.05\ \mathrm{mJ}\), and \(\omega_0=9.90\ \mathrm{s^{-1}}\). The damping
ratio is declared as \(\zeta=0.005\); the level rings.

This is the **proven conventional concept**: a few tens of kilovolts shift the
liquid level, and \(z(t)\) is a lightly damped worldline. It is an electrostatic
level actuator, not a gravitational effect. The actuator changes the level; it
does not levitate the device.

## The GR baseline

The electrostatic energy has an equivalent mass

\[
M_E=\frac{U_E}{c^2}.
\]

For the nominal device, \(M_E=5.62\times10^{-20}\ \mathrm{kg}\), and the
fractional weight shift is

\[
\frac{\Delta F_g}{Mg}=\frac{U_E}{M c^2}=4.36\times10^{-19}.
\]

This is the standard mass-energy channel: present, and negligible. It is a
fractional weight shift, not a level shift.

## The electrogravitic coupling

Define the gravitational mass as

\[
M_g=M+\kappa M_E,
\qquad
M_g<0\iff \kappa<-\frac{M c^2}{U_E}.
\]

The broad principle is the dimensionless coupling \(\kappa\): \(\kappa=+1\) is
the standard GR mass-energy baseline and **adds** weight; lift requires a
negative \(\kappa\). The signed target is

\[
\kappa_*=-\frac{M c^2}{U_E}=-\frac{L c^2}{2g z_*^2}
=-2.29\times10^{18}.
\]

The target is material-independent at fixed geometry and \(z_*\): the voltage
and the EM energy scale with the density, but \(\kappa_*\) depends only on
\(L\), \(c\), \(g\), and \(z_*\). The conventional electrostatic force \(F_E\)
is not in this ledger; it is the actuator. The page keeps the two apart.

## The 4D reading

Write the worldline as \(x^\mu=(t,x,y,z)\). In the weak-field limit the
Newtonian potential enters the metric as

\[
g_{00}=-\left(1+\frac{2\Phi}{c^2}\right),
\qquad
\Phi=gz+\Phi_{\rm EM}.
\]

The EM energy is a \(T_{00}\) source. The dimensionless metric perturbation from
the EM equivalent mass is

\[
h_{00}=\frac{2GM_E}{c^2r}=\frac{2GU_E}{c^4r}
\approx8.3\times10^{-46}
\]

at \(r\sim0.1\ \mathrm m\). The Schwarzschild radius of the same equivalent mass
is \(r_s=2GM_E/c^2\approx8.3\times10^{-47}\ \mathrm m\); \(h_{00}=r_s/r\). The
model solves the \(1+1\)D slice \((z,t)\), not the full Einstein equations. The
fourth coordinate \(t\) is the time of the worldline and of the damped
oscillator. The ADM conventions are on
[the time and scalar sectors page](time-and-scalar-sectors.md).

## Liquid metal and electrolyte

The liquid-metal properties are **declared model parameters**, not sourced
empirical data:

| Medium | \(\rho\) (kg/m\(^3\)) | \(M\) (kg) | \(V_*\) (kV) | \(U_E\) (J) | \(U_E/(Mc^2)\) | \(\kappa_*\) | Note |
|---|---:|---:|---:|---:|---:|---:|---|
| Galinstan | 6440 | 0.1288 | 56.1 | \(5.05\times10^{-3}\) | \(4.36\times10^{-19}\) | \(-2.29\times10^{18}\) | oxide skin not modelled |
| Mercury | 13534 | 0.2707 | 81.3 | \(1.06\times10^{-2}\) | \(4.36\times10^{-19}\) | \(-2.29\times10^{18}\) | toxicity not modelled |
| Sodium | 927 | 0.0185 | 21.3 | \(7.27\times10^{-4}\) | \(4.36\times10^{-19}\) | \(-2.29\times10^{18}\) | reactivity not modelled |
| Seawater | 1025 | 0.0205 | ~22 | — | — | — | screened/EHD; invalid |

The voltage scales as \(\sqrt{\rho}\); the EM-energy fraction and \(\kappa_*\)
are independent of the medium at fixed geometry. The peak field at the inner
conductor is

\[
E_{\rm peak}=\frac{V_*}{a\ln(b/a)}.
\]

For \(b/a=2\), \(E_{\rm peak}=14.3\ \mathrm{MV/m}\) for Galinstan and the peak
electrostatic pressure is 0.72 of the mean driving pressure. The lower-field
variant \(b/a=4\) gives \(10.1\ \mathrm{MV/m}\) and a pressure ratio of 0.36;
it is the recommended design. The insulation and meniscus stress are the
practical constraints.

The electrolyte is different. Seawater has \(\rho=1025\ \mathrm{kg/m^3}\),
\(\sigma=4\ \mathrm{S/m}\), and \(\epsilon_r=80\). The field is screened on the
Debye length (about \(0.3\ \mathrm{nm}\)); the force is ion wind/Maxwell stress,
not a simple capacitance. The seawater row is flagged invalid for the simple
model. Electrolysis and EHD are not modelled. This is the medium-response link
to [the waterspout model](waterspout.md).

## What the model returns

The four panels show the level control \(z(t)\), the voltage for a level shift,
the required coupling, and the effective potential.

![Electrogravitic U-tube: level control, voltage for a level shift, required coupling, and effective potential](../figures/electrogravitic_utube.png#only-light)
![Electrogravitic U-tube (dark): level control, voltage for a level shift, required coupling, and effective potential](../figures/electrogravitic_utube-dark.png#only-dark)

*Top left: the level control \(z(t)\) for voltage fractions of \(V_*\). Top
right: the voltage required for a level shift, for the four media. Bottom left:
the required coupling \(\lvert\kappa_*\rvert\) against \(z_*\), with the
tabletop marker and the \(\kappa=1\) baseline. Bottom right: the effective
potential for the same voltage fractions. Model output, not a measurement.*

## Where it fits

| Layer | What the model supplies | Where it fits |
|---|---|---|
| Conventional EM | \(V_*\), \(F_E\), \(z(t)\) | the electrostatic baseline; the electrolyte is the ion-wind/EHD channel |
| GR mass-energy | \(M_E=U_E/c^2\), fractional shift | the standard stress-energy baseline |
| Electrogravitic coupling | \(\kappa_*\) for lift | the A2/light-scalar target |
| 4D reading | \(z(t)\), \(g_{00}\) | the weak-field limit of the metric |

- **A2:** the light scalar is a conditional source channel. The model reports
  \(S=-U_E\) and \(\int F^2=4\mu_0S\); it invents no \(\varphi\), \(\Lambda\),
  \(\mu\), or \(\beta\). A scalar-tensor reading with \(\beta=O(1)\) is about 18
  orders short of \(\lvert\kappa-1\rvert\sim2\times10^{18}\). The model gives
  the target, not a detection.
- **Scalar map:** the device is an energy/medium response, not a fifth vacuum
  object. It belongs beside the medium-polarization discussion, not the
  vacuum-mode table.
- **A3:** not directly; the 4D reading is the weak-field metric, not the
  horizon KMS theorem.
- **Claim status:** the current assessment is provisional. The conventional
  actuator is real; the coupling is the open hypothesis. The
  [electrogravitics dossier](../claims/taxonomy.md#electrogravitics) records
  the current assessment; this page does not move it.

The guided lab version is [Lab 13](../lab/electrogravitic-utube.md).

## What would revise the assessment

The page states the evidence that would revise the claim, rather than treating
the current status as final:

| Step | Measurement | What it would show |
|---|---|---|
| Conventional actuator | \(V\), \(F_E\), \(z(t)\) | the electrostatic baseline; not a gravity effect |
| Residual \(z\)-force | \(F_z-F_E\) at fixed \(U_E\) | a coupling signal correlated with \(U_E\) |
| Vacuum/liquid-metal null | exclude ion wind, outgassing, chamber fields; replicate | the claim's existing upgrade condition |
| Coupling scaling | residual vs \(U_E/c^2\) | the sign and magnitude of \(\kappa\) |
| Independent replication | same residual in a second lab | a claim-level result, not a model |

The model supplies the target \(\kappa_*\) and the geometry; a measurement
supplies the revision. If the residual is consistent with zero, the current
assessment stands. If it scales as \(U_E/c^2\) with a nonzero \(\kappa\), the
claim's antigravity component becomes a measured effect. The page does not
prejudge which outcome occurs.

## Reproduce

```bash
uv run python -m sims.electrogravitic_utube --quick
uv run pytest tests/test_sims_electrogravitic_utube.py -q
make figures
```

The Python module is
[`sims/electrogravitic_utube.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/electrogravitic_utube.py);
the tests are
[`tests/test_sims_electrogravitic_utube.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/tests/test_sims_electrogravitic_utube.py);
the non-claim registry entry is
[`claims/exploration-registry.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/claims/exploration-registry.yml).

## What this does not show

!!! warning "Model, not measurement"
    This page reports a model calculation. It is not a measurement of an
    electrogravitic effect, a scalar field, or an antigravity device. The
    liquid-metal properties are declared model parameters; the electrolyte is
    flagged invalid for the simple capacitance model. The current claim
    assessment is provisional; the model does not move it.

The model does not resolve the surface chemistry of Galinstan, the handling of
sodium and mercury, the meniscus/insulation limits, the electrolysis and EHD
of the electrolyte, or the full 4D metric. Those are the stated assumptions.

## References

- J. D. Jackson, *Classical Electrodynamics* (coaxial capacitance and EM
  energy).
- L. D. Landau and E. M. Lifshitz, *Electrodynamics of Continuous Media*
  (fields in media and Maxwell stress).
- T. Bahder and C. Fazi, "Force on an Asymmetric Capacitor" (2003), as cited
  in the [electrogravitics dossier](../claims/taxonomy.md#electrogravitics).
- [Time and scalar sectors](time-and-scalar-sectors.md) for the ADM and
  4D conventions.
- [The scalar sector](scalar-sector.md#the-classification-table) for the
  classification, [the generous case](generous-case.md#the-hypothesis-ladder)
  for A2, and [the waterspout](waterspout.md) for the medium-response
  comparison.
- [The simulation review](../figures/simulations.md).
