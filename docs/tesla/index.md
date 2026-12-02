# Tesla: the engineering is real; the scalar reading is not

Tesla's reputation survives on two different things: equipment that worked and
claims that outran it. The polyphase motor, the Tesla coil, and high-frequency
resonant transfer are engineering. The idea that the same apparatus launched a
non-Hertzian scalar wave through the Earth is a separate claim, and the patents
do not demonstrate it.

The chronology — the 1895 laboratory fire, the Colorado Springs notebook, and
the 1904 collapse of Wardenclyffe funding — is on
[the Tesla thread](../maxwell/06-the-tesla-thread.md). This page is the
technical case. The claim assessment is
[the wireless-power essay](../essays/0002-tesla-wireless-power.md). The later
scalar-wave attribution is on
[the scalar-potential lineage](../maxwell/07-tesla-stargate-scalar-lineage.md).

## The archive correction

The Internet Archive item often cited as `us-613809` is not a single patent. It
is an uploader bundle of 111 Tesla patent PDFs; the item date `1928-01-03` is
the latest grant in the set. Two records get conflated:

| Patent | Title | Filed | Granted |
|---|---|---|---|
| US334823 | Commutator for Dynamo-Electric Machines | 1885-05-06 | 1886-01-26 |
| US613809 | Method of and Apparatus for Controlling Mechanism of Moving Vessels or Vehicles | 1898-07-01 | 1898-11-08 |

US613809 is the wireless remote-control patent. US334823 is an early dynamo
patent that happens to sit in the same bundle. The generated catalog is in
[the patent index](patent-index.md); the grouping is in
[patent families](patent-families.md).

## The three real engineering cores

**Resonant near-field coupling.** Two high-\(Q\) LC circuits exchange energy
efficiently when their frequencies match and their coupling is strong enough.
The passive two-mode theorem is exact:

\[
\eta(\kappa)=\frac{4\kappa^2}{(1+\kappa^2)^2}\le1,
\]

with maximum one at critical coupling \(\kappa=1\). The theorem is
field-agnostic for two passively coupled linear modes; the electrical circuit
is one realization. A scalar channel needs a third port, active gain, or a
non-Maxwell field equation (C5 on
[the scalar sector](../study/scalar-sector.md)). The
[coupled-resonator demo](../lab/tesla-resonator.md) shows the exchange; the
full argument, including the coupled-mode equations, is in
[the Tesla essay](../essays/0002-tesla-wireless-power.md) and
[the scalar-sector lab](../lab/scalar-sector.md).

**The Earth-ionosphere cavity.** The Earth-ionosphere system supports ELF
resonances. The ideal perfect-conductor estimate is

\[
f_n=\frac{c}{2\pi R}\sqrt{n(n+1)},
\]

which gives about 10.6 Hz for \(n=1\). The observed fundamental is near 7.8 Hz.
The difference is a limitation of the toy cavity model, not evidence of a scalar
channel. The [Schumann demo](../lab/schumann-cavity.md) makes the gap visible.

**Near field versus radiation.** A Hertzian dipole has \(1/r^3\), \(1/r^2\),
and \(1/r\) terms. Only the transverse \(1/r\) terms radiate. A strong reactive
near field is not a new propagating mode. The
[near/far demo](../lab/near-far-dipole.md) separates the regimes.

## What would make it non-Hertzian?

Tesla described his system against Hertzian radiation and as earth-current
transmission. The hyphenated label "non-Hertzian" is later shorthand; the
checked 1893 lecture and 1919 article do not use it. "Earth resonance" is
Tesla's own idea. There are four readings:

- near-field inductive coupling, which Hertzian theory already describes;
- ground-return or surface-wave propagation;
- ELF cavity modes in the Earth-ionosphere waveguide;
- a genuine longitudinal vacuum mode, which would require a photon mass or a
  medium.

The first three are real engineering or geophysics. The fourth is the strong
claim, and it needs a distinct signature: the Proca dispersion, or a
medium-dependent mode that disappears in vacuum. The passive two-mode bound
already fixes what the first three can do; a scalar channel would have to add
a third port or gain, not merely a strong near field. The patents describe
apparatus and claims, not that signature.

## What would decide it

A calibrated two-coil efficiency measurement versus distance and frequency,
with input power, load power, and all losses measured, would test the
conventional near-field model. A scalar channel would need a distance or
shielding dependence that the conventional model cannot fit. The
[Tesla coil efficiency protocol](../experiments/tesla-coil-efficiency.md) and
[Schumann observation protocol](../experiments/schumann-observation.md) specify
the measurements.

The corpus supports real resonant engineering. It does not support over-unity,
free energy, or a demonstrated scalar channel.

## What this unlocks

Tesla supplies an application and an engineering vocabulary, not a new field.
The next page assesses the wireless-power claim directly. After that, Part II
turns to Kozyrev's different non-electromagnetic model; the Tesla-to-Stargate
lineage follows the Kozyrev case.

## References

- [The Tesla thread: history](../maxwell/06-the-tesla-thread.md)
- [Tesla wireless power: the claim](../essays/0002-tesla-wireless-power.md)
- [The scalar-potential lineage](../maxwell/07-tesla-stargate-scalar-lineage.md)
- [Patent index](patent-index.md) · [Patent families](patent-families.md)
