# Interactive lab: coupled Tesla resonators

**Companion:** [Tesla, wireless power, and the "non-Hertzian" question](../essays/0002-tesla-wireless-power.md)

**Claims touched:** [`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian)

!!! warning "Toy model, not a measurement"
    This canvas is a browser schematic of two ideal coupled LC tanks. It is not
    a measurement of a Tesla coil, and it has no gain channel.

<div class="lab" data-lab="tesla-resonator">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="tr-desc">
Two coupled LC tanks exchange energy; a load-efficiency curve responds to coupling and Q.
</canvas>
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

## What the demo computes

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

## What it does not show

- No coil geometry, ground return, radiation, or dielectric loss beyond \(Q\).
- No over-unity: the efficiency is a load fraction, not a gain.
- No measurement of a Tesla coil or a long-distance transfer.

The toy is the simplest model that reproduces the engineering core: resonant
exchange is real, and it is bounded.

## Try this

1. Set \(k=0.05\). The beat is slow and the efficiency at \(Q=1000\) is already
   near \(0.9996\).
2. Lower \(Q\) to 10. The peak efficiency drops because the loss resistance is
   no longer negligible against the coupling.
3. Raise \(k\) to 0.5. The modes separate and the energy exchange is fast.
4. Compare the curve with the static
   [coupled-resonator diagram](../figures/tesla_resonator.png). The animation
   adds the time domain; the diagram adds the parameter sweep.

## References

- [Tesla wireless power](../essays/0002-tesla-wireless-power.md)
- [Two-coil efficiency protocol](../experiments/tesla-coil-efficiency.md)
- [Simulation source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/tesla_resonator.py)
