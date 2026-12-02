# Tesla, wireless power, and the "non-Hertzian" question

**Claim ID:** `tesla-non-hertzian`

**Evidence tier:** T0/T2 for the engineering; T4/T6 for the scalar interpretation

**Status:** engineering core `supported`; "scalar wave" interpretation `unsupported`.

For the 1895 fire, the Colorado Springs notebook, and the 1904 Wardenclyffe
funding collapse, see [the Tesla thread](../maxwell/06-the-tesla-thread.md).
This essay is the technical case; that page is the historical chronology.

## The archive-item correction

The Internet Archive item cited in the project brief is
[`us-613809`](https://archive.org/details/us-613809). It is not a single patent.
It is an uploader item containing **111 Tesla patent PDFs**; the item date
`1928-01-03` is the latest grant in the set. The local directory
`~/Downloads/Tesla Patents/` contains exactly the same 111 filenames.

Two patents are often conflated:

| Patent | Title | Filed | Granted |
|---|---|---|---|
| US334823 | Commutator for Dynamo-Electric Machines | 1885-05-06 | 1886-01-26 |
| US613809 | Method of and Apparatus for Controlling Mechanism of Moving Vessels or Vehicles | 1898-07-01 | 1898-11-08 |

US613809 is the wireless remote-control patent. US334823 is an early dynamo
patent that happens to be inside the same bundle. The full generated index is
[`docs/tesla/patent-index.md`](../tesla/patent-index.md); the machine-readable
catalog is [`sources/catalog/tesla-patents.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sources/catalog/tesla-patents.yml).
A first-pass grouping by technology is in
[`docs/tesla/patent-families.md`](../tesla/patent-families.md).

## What Tesla actually built

Tesla's demonstrated engineering includes:

- the AC induction motor and polyphase transmission (US381968, US382280,
  US454622);
- high-frequency resonant transformers and Tesla coils (US645576, US649621);
- wireless remote control (US613809);
- high-Q resonant power experiments and the magnifying transmitter (US787412,
  US1119732).

The patent claims are not all equally evidenced. US685957 and US685958 describe
radiant-energy conversion; the patent language is broader than any demonstrated
conversion efficiency. That is a T0 source about what Tesla claimed, not a
measurement.

## Steelman: what is physically real

Tesla's intuition has three real cores.

### 1. Resonant near-field coupling

Two high-Q LC circuits exchange energy efficiently when their resonant
frequencies match. The coupling falls with distance, but the efficiency can be
high at short range. A toy coupled-resonator model is shown in the
[diagram](../figures/tesla_resonator.png); the Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/tesla_resonator.py)
is on GitHub:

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

The simulation shows complete energy exchange near critical coupling and no
gain. The model is a toy; it is not a measurement of a Tesla coil.

![Coupled LC exchange and efficiency vs coupling](../figures/tesla_resonator.png#only-light)
![Coupled LC exchange and efficiency vs coupling](../figures/tesla_resonator-dark.png#only-dark)

*Left: energy sloshes between the two circuits. Right: load efficiency versus
coupling for the toy parameters. The model has no gain channel.*

### 2. The Earth-ionosphere cavity

The Earth-ionosphere system supports extremely low-frequency resonances
(Schumann resonances), with an observed fundamental near 7.8 Hz. The ideal
perfect-conductor cavity estimate is

\[
f_n=\frac{c}{2\pi R}\sqrt{n(n+1)},
\]

which gives about 10.6 Hz for \(n=1\). The offset from the observed 7.8 Hz is a
real limitation of the toy model, not a refutation of the cavity. See the
[diagram](../figures/earth_ionosphere.png) and the Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/earth_ionosphere.py).

![Ideal Schumann modes vs observed values](../figures/earth_ionosphere.png#only-light)
![Ideal Schumann modes vs observed values](../figures/earth_ionosphere-dark.png#only-dark)

*The perfect-conductor cavity overestimates the observed frequencies; the
difference is a model limitation, not a measurement of a scalar channel.*

### 3. Near-field vs radiation

A Hertzian dipole has \(1/r^3\), \(1/r^2\), and \(1/r\) terms. Only the
transverse \(1/r\) terms radiate; the radial near field is reactive. The
[near/far animation](../lab/near-far-dipole.md) and
[diagram](../figures/near_far_field.png) show the scaling; the Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/near_far_field.py)
recovers the Larmor power. This is the quantitative reason a strong near-field
component is not evidence of a new propagating mode.

## What would make it "non-Hertzian"?

Tesla described his system against Hertzian radiation and as earth-current
transmission. The hyphenated label "non-Hertzian" is later shorthand; the checked
1893 lecture and 1919 article do not use it. "Earth resonance" is Tesla's own
idea. There are several conventional readings:

- near-field inductive coupling, which Hertzian theory already describes;
- ground-return or surface-wave propagation;
- ELF cavity modes in the Earth-ionosphere waveguide;
- a genuine longitudinal vacuum mode, which would require a photon mass or a
  medium.

The first three are real engineering or geophysics. The fourth is the strong
claim, and it needs a distinct signature: a longitudinal vacuum mode with the
Proca dispersion, or a medium-dependent mode that disappears in vacuum. The
patents do not demonstrate that signature. They describe apparatus and claims.

In 1919 Tesla put the alternative as directly as he ever did: "the transmission
thru the earth is in every respect identical to that thru a straight wire," and
the effects "will be found to be due to earth currents." That is an
earth-current application of Maxwell's equations, not a scalar field theory. The
later scalar reading is traced on
[the lineage page](../maxwell/07-tesla-stargate-scalar-lineage.md).

## The long-distance power claim

The steelman is that a high-Q resonator can store energy and transfer it
efficiently to a matched receiver at a distance. The constraints are:

- coupling falls with distance (roughly \(1/r^3\) for a small coil pair in the
  quasi-static limit);
- a high-Q resonator is narrowband, so the source and receiver must be tuned;
- losses in the ground, ionosphere, and receiver load are real;
- no patent or demonstration in this corpus shows over-unity or a new energy
  channel.

A feasible test is a calibrated two-coil efficiency measurement versus distance
and frequency, with input power, load power, and all losses measured. The
prediction of the conventional model is a smooth decrease with distance; a
scalar channel would need to show a distance dependence or shielding dependence
that the conventional model cannot fit.

## Assessment

| Question | Assessment |
|---|---|
| Did Tesla build real resonant and polyphase equipment? | Yes. |
| Is near-field wireless power real? | Yes, at short range and with finite efficiency. |
| Does "earth resonance" name a real phenomenon? | Yes: Schumann resonances and ELF cavity modes. |
| Do the patents demonstrate a scalar/longitudinal vacuum mode? | No. |
| Does the corpus support free energy or over-unity? | No. |

**Upgrade condition:** a replicated experiment showing a longitudinal vacuum
mode, or a long-distance power transfer whose distance/shielding dependence
cannot be fit by conventional near-field, ground-return, or cavity models.

## References

- N. Tesla, US334823, US613809, US381968, US382280, US454622, US645576,
  US649621, US685957, US685958, US787412, US1119732.
- N. Tesla, "The True Wireless," *Electrical Experimenter* 7(1) (1919),
  28–30, 61–63, 87.
- W. O. Schumann, "Über die strahlungslosen Eigenschwingungen einer leitenden
  Kugel…," *Zeitschrift für Naturforschung* 7a (1952), 149.
- [`docs/tesla/patent-index.md`](../tesla/patent-index.md)
- [`sources/analysis/stargate_concordance.md`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sources/analysis/stargate_concordance.md)
  for the separate Stargate corpus context.
