# Protocol: Schumann-resonance observation

**Claim ID:** `tesla-non-hertzian`

**Status of claim:** earth-ionosphere cavity modes are established; Tesla's
"earth resonance" language is partly vindicated as cavity physics, not as a
scalar channel

**Protocol status:** design sketch, not a completed experiment

## Goal

Observe the Earth-ionosphere cavity resonances and compare them with the ideal
spherical-cavity model in the [Schumann diagram](../figures/earth_ionosphere.png)
and the Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/earth_ionosphere.py).

## Apparatus

- A sensitive ELF electric or magnetic field sensor (for example, a large loop
  or a vertical whip) with a low-noise preamplifier.
- A digitizer with a stable clock and mains-notch filtering.
- A quiet-site survey (power lines, railways, equipment).
- A weather/lightning log, since lightning is the excitation source.

## Measurement

1. Record long time series (hours) at a fixed site.
2. Compute the power spectral density and identify peaks near the expected
   Schumann bands.
3. Compare peak frequencies and \(Q\) with the ideal model and with published
   observations.
4. Repeat at a second site and at different local times.

## What the model does and does not predict

The perfect-conductor cavity formula

\[
f_n=\frac{c}{2\pi R}\sqrt{n(n+1)}
\]

gives about 10.6 Hz for \(n=1\), while the observed fundamental is near 7.8 Hz.
The offset is a model limitation (finite ionosphere, conductivity, day/night
asymmetry), not evidence for a scalar channel. The observation tests the cavity
picture, not the scalar-wave hypothesis.

## Decision

- **Support for the cavity picture:** peaks at the expected bands with
  site/time-dependent structure consistent with the cavity and lightning
  excitation.
- **Null for a scalar channel:** the observation does not by itself test a
  scalar channel; it is a steelman of the conventional earth-resonance core.
- **Anomaly:** a peak or modulation that cannot be explained by cavity modes,
  lightning, or local interference; follow up with a shielded/differential
  sensor.

## Upgrade condition

This protocol does not directly upgrade `tesla-non-hertzian`; it establishes the
conventional baseline against which a stronger claim would have to be compared.
