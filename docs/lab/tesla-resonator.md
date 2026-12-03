# Lab 09 — Two-mode transfer: how much power can two modes carry?

**Claim:** [`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian) ·
**Status:** engineering core supported; scalar interpretation unsupported ·
**Type:** interactive model ·
**What this lab tests:** the passive two-mode transfer bound.
{: .lab-meta }

## The question

Tesla's engineering core is resonant coupling: two high-\(Q\) circuits exchange
energy when their frequencies match. The scalar question is whether that
exchange needs a new channel. This lab shows the conventional two-mode exchange
and the ceiling it imposes. If the ceiling is already one, a scalar channel
would need a third port, active gain, or a non-Maxwell field equation.

## Predict

Before moving the sliders: if the quality factor \(Q\) drops, does the peak
efficiency rise or fall? Can any passive setting make the load efficiency exceed
one?

## The model

<div class="lab" data-lab="tesla-resonator">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="tr-desc">
Two coupled LC tanks exchange energy; a load-efficiency curve responds to coupling and Q.
</canvas>
<p class="lab-caption">Two ideal resonant circuits connected by a tunable coupling. Energy sloshes between them; the lower plot shows the load efficiency. Model output, not a measurement.</p>
<p id="tr-desc" class="sr-only">
Two ideal resonant circuits connected by a tunable coupling. Energy sloshes
between them; the lower plot shows the steady-state load efficiency for the same
coupling and quality factor. There is no gain.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Coupled resonator controls">
<label>Coupling k
<input type="range" data-control="coupling" min="0.02" max="0.5" step="0.01" value="0.1">
<output class="lab-output" data-output="coupling"></output>
</label>
<label>Quality factor Q
<input type="range" data-control="quality" min="10" max="1000" step="10" value="1000">
<output class="lab-output" data-output="quality"></output>
</label>
<div class="lab-buttons">
<button type="button" data-action="play">Play</button>
<button type="button" data-action="step">Step</button>
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-e">tank 1</span>
<span class="legend-b">tank 2</span>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>Coupling k</th><td data-value="coupling"></td></tr>
<tr><th>Quality factor Q</th><td data-value="quality"></td></tr>
<tr><th>Lower normal mode</th><td data-value="omega-minus"></td></tr>
<tr><th>Upper normal mode</th><td data-value="omega-plus"></td></tr>
<tr><th>Load efficiency</th><td data-value="efficiency"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The equations and static figures below still apply.</p>
<noscript><p>JavaScript is disabled. The static coupled-resonator figure and the equations below still apply.</p></noscript>
</div>

### What the model computes

For two identical lossless tanks with mutual inductance \(M=k\sqrt{L_1L_2}\),
the normal modes are

\[
\omega_\pm^2=\frac{\omega_0^2}{1\mp k}.
\]

The animation shows the beat between those modes: energy leaves tank 1, arrives
at tank 2, and returns. The lower curve is the steady-state load efficiency of
the same two-port at resonance,

\[
\eta=\frac{k^2}{k^2+Q^{-2}},
\]

where \(Q=\sqrt{L/C}/R\). Changing \(k\) or \(Q\) changes both the beat and the
efficiency curve.

## What you are seeing

At strong coupling the beat is fast; at weak coupling the energy exchange is
slow. The efficiency curve is a load fraction: it approaches one when the
coupling is strong relative to the loss, and falls when \(Q\) is low. There is no
setting where the curve exceeds one.

## Check

!!! question "Check"
    Set \(k=0.05\) and \(Q=1000\). What is the efficiency? Lower \(Q\) to 10
    without changing \(k\): does the efficiency rise or fall? What is the
    maximum possible efficiency?

??? note "Answer"
    At \(k=0.05\), \(Q=1000\), the efficiency is close to \(0.9996\). Lowering
    \(Q\) to 10 lowers it, because the loss resistance \(Q^{-1}\) is no longer
    negligible against the coupling \(k\). The maximum is one, at critical
    coupling; a passive two-mode network cannot exceed it.

## What this establishes

Two passively coupled modes transfer at most unit efficiency; the maximum is at
critical coupling. Tesla's engineering core is real and bounded. This is the
passive face of the cavity response, and it is C5 on
[the scalar sector](../study/scalar-sector.md). A scalar channel would have to
add a third port, active gain, or a non-Maxwell field equation.

## Static fallback

![Coupled-resonator model: energy exchange and load efficiency versus coupling](../figures/tesla_resonator.png#only-light)
![Coupled-resonator model: energy exchange and load efficiency versus coupling (dark)](../figures/tesla_resonator-dark.png#only-dark)

*The time-domain beat and the steady-state efficiency sweep. Model output, not a
measurement.*

## What it does not show

!!! warning "Model, not measurement"
    This is a browser schematic of two ideal coupled LC tanks. It is not a
    measurement of a Tesla coil, and it has no gain channel.

The model has no coil geometry, ground return, radiation, or dielectric loss
beyond \(Q\). It does not measure a Tesla coil or a long-distance transfer. The
engineering core is resonant exchange; the scalar interpretation is a separate
claim.

## References

- [Tesla wireless power](../essays/0002-tesla-wireless-power.md)
- [Two-coil efficiency protocol](../experiments/tesla-coil-efficiency.md)
- [Python source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/tesla_resonator.py)

**Previous:** [Lab 08 — Exact to lumped](helmholtz-limit.md) · **Next:** [Lab 10 — The Schumann cavity](schumann-cavity.md)
{: .lab-next }
