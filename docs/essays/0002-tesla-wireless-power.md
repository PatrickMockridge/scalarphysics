# Tesla, wireless power, and the "non-Hertzian" question

**Claim ID:** `tesla-non-hertzian`

**Status:** engineering core `supported`; "scalar wave" interpretation `unsupported`.

This is the claim-focused assessment. The chronology is on
[the Tesla thread](../maxwell/06-the-tesla-thread.md), the technical case and
the archive correction are on [the Tesla case](../tesla/index.md), and the
later attribution is on
[the scalar-potential lineage](../maxwell/07-tesla-stargate-scalar-lineage.md).

## What is physically real

Tesla's intuition has three real cores.

**Resonant near-field coupling.** Two high-\(Q\) LC circuits exchange energy
efficiently when their frequencies match:

\[
L_1\ddot q_1+\frac{q_1}{C_1}+M\ddot q_2=0,\qquad
L_2\ddot q_2+\frac{q_2}{C_2}+M\ddot q_1=0,
\]

with \(M=k\sqrt{L_1L_2}\). The normal modes are

\[
\omega_\pm^2=
\frac{\omega_1^2+\omega_2^2
\pm\sqrt{(\omega_1^2-\omega_2^2)^2+4k^2\omega_1^2\omega_2^2}}
{2(1-k^2)}.
\]

The coupled-resonator model shows complete exchange near critical coupling and
no gain channel. The passive two-mode theorem is exact:

\[
\eta(\kappa)=\frac{4\kappa^2}{(1+\kappa^2)^2}\le1,
\qquad
1-\eta(\kappa)=\frac{(\kappa^2-1)^2}{(1+\kappa^2)^2},
\]

with maximum one at \(\kappa=1\). It is field-agnostic for two passively
coupled linear modes; the circuit is one realization. It is a toy, not a
measurement of a Tesla coil, and a scalar channel needs a third port or gain
(C5 on [the scalar sector](../study/scalar-sector.md)).

**The Earth-ionosphere cavity.** The Earth-ionosphere system supports ELF
resonances. The ideal perfect-conductor estimate gives about 10.6 Hz for the
fundamental; the observed value is near 7.8 Hz. The offset is a limitation of
the toy cavity, not a scalar signal.

**Near field versus radiation.** A Hertzian dipole has \(1/r^3\), \(1/r^2\),
and \(1/r\) terms. Only the transverse \(1/r\) terms radiate. A strong reactive
near field is not a new propagating mode.

## What would make it non-Hertzian?

Tesla described his system against Hertzian radiation and as earth-current
transmission. The hyphenated label is later shorthand; the checked 1893 lecture
and 1919 article do not use it. There are four readings:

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
apparatus and claims, not that signature. The full Proca bound is on
[the Proca page](../maxwell/05-longitudinal-proca-bounds.md); the two-mode
bound is on [the scalar-sector lab](../lab/scalar-sector.md).

## The long-distance power claim

The steelman is that a high-\(Q\) resonator can store energy and transfer it
efficiently to a matched receiver at a distance. The constraints are:

- coupling falls with distance (roughly \(1/r^3\) for a small coil pair in the
  quasi-static limit);
- a high-\(Q\) resonator is narrowband, so source and receiver must be tuned;
- losses in the ground, ionosphere, and receiver load are real;
- no patent or demonstration in this corpus shows over-unity or a new energy
  channel.

A feasible test is a calibrated two-coil efficiency measurement versus distance
and frequency, with input power, load power, and all losses measured. The
conventional model predicts a smooth decrease with distance; a scalar channel
would need a distance or shielding dependence that the conventional model
cannot fit.

## Assessment

| Question | Assessment |
|---|---|
| Did Tesla build real resonant and polyphase equipment? | Yes. |
| Is near-field wireless power real? | Yes, at short range and with finite efficiency. |
| Does "earth resonance" name a real phenomenon? | Yes: Schumann resonances and ELF cavity modes. |
| Do the patents demonstrate a scalar/longitudinal vacuum mode? | No. |
| Does the corpus support free energy or over-unity? | No. |

**Upgrade condition:** a replicated experiment showing a longitudinal vacuum
mode, or a long-distance power transfer whose distance or shielding dependence
cannot be fit by conventional near-field, ground-return, or cavity models.

## What this unlocks

The engineering is real; the scalar reading is not. The next case is Kozyrev's
time-density model, which supplies a different non-electromagnetic coupling.
Read [the Kozyrev case](../kozyrev/index.md) next; the attribution from Tesla's
earth-current vocabulary to the Stargate documents is on
[the lineage page](../maxwell/07-tesla-stargate-scalar-lineage.md).

## References

- N. Tesla, US334823, US613809, US381968, US382280, US454622, US645576,
  US649621, US685957, US685958, US787412, US1119732.
- N. Tesla, "The True Wireless," *Electrical Experimenter* 7(1) (1919),
  28–30, 61–63, 87.
- W. O. Schumann, "Über die strahlungslosen Eigenschwingungen einer leitenden
  Kugel…," *Zeitschrift für Naturforschung* 7a (1952), 149.
- [The Tesla case](../tesla/index.md) ·
  [The scalar-potential lineage](../maxwell/07-tesla-stargate-scalar-lineage.md)
