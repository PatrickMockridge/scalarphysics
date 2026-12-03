# Lab 04 — The Proca cost: what would a third mode require?

**Claim:** [`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum), [`light-scalar-field`](../claims/taxonomy.md#light-scalar-field) · **Status:** no evidence; strongly constrained · **Type:** interactive model · **What this lab tests:** the mass cost of a third mode.
{: .lab-meta }

## The question

A third vacuum polarization is possible only if the photon has a mass. The cost
is a mass gap, and the photon-mass bound is the strongest constraint in the
argument. This lab shows the cost: the longitudinal weight for an assumed mass,
and the mass a 100 MHz mode would require.

## Predict

Before moving the mass slider: at \(\omega=2\omega_0\), what is the longitudinal
weight \(w=(\omega_0/\omega)^2\)? What photon mass would a 100 MHz longitudinal
mode require, relative to the PDG bound?

## The model

<div class="lab" data-lab="proca-longitudinal">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="proca-desc">
Two log-log plots: longitudinal weight versus frequency, and required photon
mass versus frequency, with the PDG bound.
</canvas>
<p class="lab-caption">The longitudinal weight for an assumed Proca mass, and the mass a mode at a given frequency would require. Model output, not a measurement.</p>
<p id="proca-desc" class="sr-only">
The left plot shows how the model longitudinal weight grows at low frequency
for a massive vector. The right plot shows the mass a longitudinal mode at a
given frequency would require, compared with the PDG bound.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Proca longitudinal-mode controls">
<label>log<sub>10</sub>(mass / eV c<sup>−2</sup>)
<input type="range" data-control="mass-log" min="-24" max="-6" step="0.1" value="-12">
<output class="lab-output" data-output="mass-log"></output>
</label>
<label>log<sub>10</sub>(frequency / Hz)
<input type="range" data-control="frequency-log" min="6" max="11" step="0.05" value="8">
<output class="lab-output" data-output="frequency-log"></output>
</label>
<label class="lab-control-row"><input type="checkbox" data-control="massless"> Massless photon (m = 0)</label>
<div class="lab-buttons">
<button type="button" data-action="100-mhz">100 MHz</button>
<button type="button" data-action="pdg-bound">PDG bound</button>
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-accent">selected mass</span>
<span class="legend-b">PDG bound</span>
<span class="legend-e">selected frequency</span>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>Mass m<sub>&gamma;</sub></th><td data-value="mass"></td></tr>
<tr><th>Frequency f</th><td data-value="frequency"></td></tr>
<tr><th>Cutoff &omega;<sub>0</sub></th><td data-value="omega0"></td></tr>
<tr><th>&omega;(k)</th><td data-value="omega"></td></tr>
<tr><th>Longitudinal weight (&omega;<sub>0</sub>/&omega;)<sup>2</sup></th><td data-value="weight"></td></tr>
<tr><th>Required mass at selected f</th><td data-value="required"></td></tr>
<tr><th>Required mass at 100 MHz</th><td data-value="required-100"></td></tr>
<tr><th>100 MHz requirement / PDG bound</th><td data-value="ratio"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The static figure and equations below still apply.</p>
<noscript><p>JavaScript is disabled. See the static Proca figure and the derivation page below.</p></noscript>
</div>

### What the model computes

A Proca mass adds a cutoff to the dispersion,

\[
\omega^2=c^2k^2+\omega_0^2,\qquad
\omega_0=\frac{m_\gamma c^2}{\hbar},
\]

and the model longitudinal weight

\[
w=\left(\frac{\omega_0}{\omega}\right)^2.
\]

A massless photon has \(w=0\): there is no longitudinal vacuum mode. A
longitudinal mode at frequency \(f\) would require

\[
m_\gamma=\frac{2\pi f\hbar}{c^2}.
\]

At 100 MHz that is about \(4.1\times10^{-7}\ \mathrm{eV}/c^2\), roughly
\(4.1\times10^{11}\) times the PDG bound of \(10^{-18}\ \mathrm{eV}/c^2\).

## What you are seeing

The weight curve rises as the frequency approaches the cutoff and falls in the
massless limit. The right-hand plot compares the required mass with the PDG
bound; the 100 MHz marker sits far above the line. The vertical gap is the
argument: the mass the mode would need is not a small correction to the bound.

## Check

!!! question "Check"
    The weight rises as \(\omega\to\omega_0\). Why is that not evidence for a
    longitudinal mode? What mass does a 100 MHz mode require?

??? note "Answer"
    The weight is a model projector weight for an assumed nonzero mass. The
    massless limit has \(w=0\), and the bound makes the cutoff tiny. A 100 MHz
    mode would need about \(4.1\times10^{-7}\ \mathrm{eV}/c^2\), roughly
    \(4.1\times10^{11}\) times the PDG bound. That is a mass cost, not a
    detection.

## What this establishes

A third vacuum polarization costs a mass gap. The photon-mass bound leaves no
room at laboratory frequencies, so a scalar claim must add a separate field or a
medium rather than relabel the Maxwell modes. The bound and the null test are on
[the Proca page](../maxwell/05-longitudinal-proca-bounds.md) and
[the null-test protocol](../experiments/longitudinal-mode-null-test.md).

## Static fallback

![Proca dispersion and the mass required for a 100 MHz longitudinal mode](../figures/proca_dispersion.png#only-light)
![Proca dispersion and the mass required for a 100 MHz longitudinal mode (dark)](../figures/proca_dispersion-dark.png#only-dark)

*The PNG is the reproducible static version. Model output, not a measurement.*

## What it does not show

!!! warning "Model, not measurement"
    This canvas is a model diagnostic. It is not a measurement, fit, or
    detection. The longitudinal weight is not a measured field amplitude.

The curves are model constraints, not a detection. The weight is a longitudinal
projector fraction, not a measured longitudinal/transverse mix. A medium effect
is not a new vacuum channel.

## References

- [Longitudinal modes, Proca mass, and the bounds](../maxwell/05-longitudinal-proca-bounds.md)
- [The longitudinal-mode null test](../experiments/longitudinal-mode-null-test.md)
- [Python source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/proca_dispersion.py)

**Previous:** [Lab 03 — Whittaker's two scalars](te-tm-decomposition.md) · **Next:** [Lab 05 — The near field](near-far-dipole.md)
{: .lab-next }
