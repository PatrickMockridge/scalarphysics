# Lab 13 — The electrogravitic question: where would a new force fit?

**Claim:** [`electrogravitics`](../claims/taxonomy.md#electrogravitics) ·
**Status:** conventional ion wind; antigravity provisional ·
**Type:** computational report ·
**What this lab tests:** the conventional actuator, the GR baseline, and the
coupling target for a new force.
{: .lab-meta }

## The question

Act III has followed the records and the null test. The null test asked what
sensitivity can exclude. This lab asks the complementary question: if a
document invokes a new force rather than a new scalar mode, where would it fit,
and what would it have to survive?

The worked example is a liquid-metal U-tube in a vertical coaxial capacitor.
The conventional electrostatic force shifts the liquid level. The broad
electrogravitic hypothesis is that the EM energy also couples to the
gravitational charge with a dimensionless strength \(\kappa\). The lab separates
the two and gives the coupling a number.

## Predict

Before reading the model:

1. A Galinstan U-tube is held at a \(20\ \mathrm{mm}\) level shift by
   \(56.1\ \mathrm{kV}\). Is the device levitated?
2. The electrostatic energy is \(5.05\ \mathrm{mJ}\). How large is its
   gravitational weight shift relative to the device weight?
3. \(\kappa=+1\) is the standard GR mass-energy baseline. Does it add weight or
   lift it? What sign is needed for lift?

## The model

The U-tube has cross-section \(A\), total liquid length \(L\), and active-arm
level \(z\). The gravitational potential is

\[
U_g(z)=\rho g A z^2,
\]

the harmonic form of the linear \(E=mgh\) limit. The coaxial capacitance is
\(C(z)=C_0+c z\), with

\[
c=\frac{2\pi\epsilon_0\epsilon_r}{\ln(b/a)},
\qquad
F_E=\tfrac12 V^2 c.
\]

The equilibrium and the natural frequency are

\[
z_*=\frac{V_*^2 c}{4\rho gA},
\qquad
V_*=\sqrt{\frac{4\rho gA z_*}{c}},
\qquad
\omega_0=\sqrt{\frac{2g}{L}}.
\]

The model uses \(A=10^{-4}\ \mathrm{m^2}\), \(L=0.2\ \mathrm m\),
\(a=5.64\ \mathrm{mm}\), \(b=11.3\ \mathrm{mm}\), \(\epsilon_r=2\), and
\(z_*=20\ \mathrm{mm}\). The liquid metal is the movable inner electrode; the
\(\epsilon_r=2\) is the gap, not the metal.

| Quantity | Galinstan result | Meaning |
|---|---:|---|
| \(V_*\) | \(56.1\ \mathrm{kV}\) | voltage for a \(20\ \mathrm{mm}\) shift |
| \(U_E\) | \(5.05\ \mathrm{mJ}\) | electrostatic energy |
| \(M_E=U_E/c^2\) | \(5.62\times10^{-20}\ \mathrm{kg}\) | equivalent mass |
| \(U_E/(Mc^2)\) | \(4.36\times10^{-19}\) | GR fractional weight shift |
| \(\kappa_*\) | \(-2.29\times10^{18}\) | coupling target for zero gravitational mass |
| \(h_{00}\) at \(0.1\ \mathrm m\) | \(8.3\times10^{-46}\) | metric perturbation |

The voltage scales as \(\sqrt{\rho}\); the EM-energy fraction and
\(\kappa_*\) are independent of the medium at fixed geometry. The peak field is
\(14.3\ \mathrm{MV/m}\) at \(b/a=2\); the lower-field variant \(b/a=4\) gives
\(10.1\ \mathrm{MV/m}\). The electrolyte is screened/EHD and is flagged invalid
for the simple capacitance model.

![Electrogravitic U-tube: level control, voltage for a level shift, required coupling, and effective potential](../figures/electrogravitic_utube.png#only-light)
![Electrogravitic U-tube (dark): level control, voltage for a level shift, required coupling, and effective potential](../figures/electrogravitic_utube-dark.png#only-dark)

*Top left: the level control \(z(t)\) for voltage fractions of \(V_*\). Top
right: the voltage required for a level shift, for the four media. Bottom left:
the required coupling \(\lvert\kappa_*\rvert\) against \(z_*\), with the
tabletop marker and the \(\kappa=1\) baseline. Bottom right: the effective
potential for the same voltage fractions. Model output, not a measurement.*

The full model, the media table, the 4D reading, and the revision path are on
[the electrogravitic U-tube study](../study/electrogravitic-utube.md).

## What you are seeing

- The top-left panel is the level control: the field shifts the liquid level,
  and \(z(t)\) rings because the damping is small.
- The top-right panel is the voltage for a level shift. Mercury needs more
  voltage than Galinstan; sodium needs less. Seawater is dashed because the
  simple capacitance model does not apply.
- The bottom-left panel is the required coupling \(\lvert\kappa_*\rvert\)
  against \(z_*\). The target falls with the square of the level, but it is
  still \(\sim10^{18}\) at the tabletop scale; the \(\kappa=1\) GR baseline is
  at the bottom of the plot.
- The bottom-right panel is the effective potential. The minima are the
  equilibrium levels for different voltages. The well is the conventional
  actuator; it is not a gravitational effect.

## Check

!!! question "Check"
    At \(z_*=20\ \mathrm{mm}\), the Galinstan U-tube is held at
    \(56.1\ \mathrm{kV}\). Is the device levitated? What does \(\kappa=+1\)
    predict for the gravitational mass?

??? note "Answer"
    No. The U-tube support carries the device weight; the field shifts the
    level. \(\kappa=+1\) is the standard GR mass-energy baseline:
    \(M_g=M+M_E\), which **adds** weight. Lift needs \(M_g<0\), so
    \(\kappa<-Mc^2/U_E=-2.29\times10^{18}\). The conventional actuator and
    the coupling are separate.

## What this establishes

- The conventional electrostatic level actuator is real: \(56.1\ \mathrm{kV}\)
  shifts the Galinstan level by \(20\ \mathrm{mm}\).
- The GR mass-energy baseline is a fractional weight shift of
  \(4.36\times10^{-19}\): present, negligible.
- The broad coupling target is \(\kappa_*=-2.29\times10^{18}\), independent of
  the medium at fixed geometry.
- The metric perturbation from the EM equivalent mass is
  \(h_{00}\sim8.3\times10^{-46}\) at \(0.1\ \mathrm m\).
- The revision path is a residual \(z\)-force correlated with \(U_E\),
  surviving ion wind, outgassing, chamber fields, and independent replication.
  If the residual is zero, the current assessment stands; if it scales as
  \(U_E/c^2\), the antigravity component becomes a measured effect.
- The current `electrogravitics` assessment is provisional. The lab does not
  move it.

The scalar connection is A2: the light scalar is a conditional source channel.
The model reports \(S=-U_E\) and \(\int F^2=4\mu_0S\); it invents no
\(\varphi\), \(\Lambda\), \(\mu\), or \(\beta\). The device is a medium/energy
response, not a fifth vacuum object. The full discussion is on
[the study page](../study/electrogravitic-utube.md).

## Reproduce

```bash
uv run python -m sims.electrogravitic_utube --quick
uv run pytest tests/test_sims_electrogravitic_utube.py -q
```

The Python module is
[`sims/electrogravitic_utube.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/electrogravitic_utube.py);
the tests are
[`tests/test_sims_electrogravitic_utube.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/tests/test_sims_electrogravitic_utube.py).

## What it does not show

!!! warning "Model, not measurement"
    This lab reports a model calculation. It is not a measurement of an
    electrogravitic effect, an antigravity device, or a scalar field. The
    liquid-metal properties are declared model parameters; the electrolyte is
    flagged invalid for the simple capacitance model. The current claim
    assessment is provisional; the lab does not move it.

The model does not resolve the surface chemistry of Galinstan, the handling of
sodium and mercury, the meniscus and insulation limits, the electrolysis and
EHD of the electrolyte, or the full 4D metric. The lab gives the conventional
baseline, the coupling target, and the test path; it does not give a detection.

## References

- [The electrogravitic U-tube study](../study/electrogravitic-utube.md)
- [The electrogravitics dossier](../claims/taxonomy.md#electrogravitics)
- [The scalar sector](../study/scalar-sector.md#the-classification-table)
- [The generous case](../study/generous-case.md#the-hypothesis-ladder)
- [The simulation review](../figures/simulations.md)

**Previous:** [Lab 12 — A null test](detection-snr.md) · **Next:** [Lab 14 — Kozyrev's arithmetic](kozyrev-consistency.md)
{: .lab-next }
