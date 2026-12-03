# Lab 14 — Kozyrev's arithmetic: why does the 1958 model fail?

**Claim:** [`kozyrev-causal-mechanics`](../claims/taxonomy.md#kozyrev-causal-mechanics) ·
**Status:** no reliable evidence; primary effect falsified ·
**Type:** interactive model ·
**What this lab tests:** the consistency conjunction.
{: .lab-meta }

## The question

Kozyrev's 1958 model assigns a pseudo-scalar \(c_2\) to the "course of time" and
a rotation-dependent force. The question is not whether the idea is
sympathetic; it is whether the arithmetic closes. This lab composes the rows
that make the stated model overdetermined: a finite \(c_2\), an instantaneous
\(1/r\) influence, constant three-dimensional flux, a passive detector, and a
net internal force.

## Predict

Before moving the causal speed: does a finite \(c_2\) make the 1 AU delay zero
or nonzero? Is a static \(1/r\) influence consistent with constant
three-dimensional flux?

## The model

<div class="lab" data-lab="kozyrev-consistency">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="kc-desc">
A rotating gyroscope, finite-c2 delay bars, and the 1/r versus 1/r² contradiction.
</canvas>
<p class="lab-caption">The Kozyrev arithmetic: finite-speed delays, the flux conflict, and the frame-dragging comparison. Model output, not a measurement.</p>
<p id="kc-desc" class="sr-only">
A rotating gyroscope with an axial force arrow, delay bars for one astronomical
unit and Sirius, and a comparison of the claimed inverse-first-power influence
with the inverse-square flux of a static three-dimensional field. The lower panel
compares the claimed weight change with frame dragging.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Kozyrev consistency controls">
<label>log<sub>10</sub>(c<sub>2</sub> / m s<sup>−1</sup>)
<input type="range" data-control="c2-log" min="3.4" max="6.4" step="0.05" value="5.845">
<output class="lab-output" data-output="c2-log"></output>
</label>
<label>Rotation speed u
<input type="range" data-control="u" min="1" max="50" step="1" value="25">
<output class="lab-output" data-output="u"></output>
</label>
<div class="lab-buttons">
<button type="button" data-action="c2-700">700 km/s</button>
<button type="button" data-action="c2-2200">2200 km/s</button>
<button type="button" data-action="c2-2-5">2.5 km/s</button>
<button type="button" data-action="play">Play</button>
<button type="button" data-action="step">Step</button>
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-e">1 AU delay / static flux</span>
<span class="legend-b">Sirius delay / claimed effect</span>
<span class="legend-accent">frame-dragging comparison</span>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>c₂</th><td data-value="c2"></td></tr>
<tr><th>Rotation speed u</th><td data-value="u"></td></tr>
<tr><th>ΔF/F = u/c₂</th><td data-value="ratio"></td></tr>
<tr><th>Delay to 1 AU</th><td data-value="delay-au"></td></tr>
<tr><th>Delay from Sirius</th><td data-value="delay-sirius"></td></tr>
<tr><th>Frame-dragging deficit</th><td data-value="frame-ratio"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The equations and static figures below still apply.</p>
<noscript><p>JavaScript is disabled. The static Kozyrev figure and the equations below still apply.</p></noscript>
</div>

### What the model computes

Kozyrev's linear force pair uses a pseudo-scalar \(c_2\):

\[
\Delta\Phi=+\,j\,\frac{u}{c_2}\,\lvert\Phi_0\rvert,\qquad
\Delta R=-\,j\,\frac{u}{c_2}\,\lvert\Phi_0\rvert .
\]

The ratio is \(u/c_2\). With \(u=25\) m/s and \(c_2=700\) km/s it is
\(3.57\times10^{-5}\), close to the claimed \(10^{-5}\). A finite \(c_2\) also
gives a delay \(d/c_2\): 2.47 days to 1 AU, about \(3.7\times10^3\) years from
Sirius.

The lower panel shows two conflicts. A static conservative field in three
dimensions has \(1/r^2\) flux, not the claimed \(1/r\). And the frame-dragging
acceleration at a laboratory rotor is about \(2\times10^8\) times smaller than
the claimed weight change.

### The conjunction

The six consistency rows compose into one conditional no-go. Each row is a
mathematical consequence, not a measurement.

| Row | Result | Source |
|---|---|---|
| Finite \(c_2\) gives a positive delay | true | `delay_table` |
| Constant flux forces \(1/r^2\) | true | `flux_table` |
| \(1/r\) flux grows with \(r\) | true | `no_inverse_r_with_constant_flux` |
| Passive group delay is positive | true | `group_delay_at_resonance` |
| Force pair cancels | true | `force_pair_cancels` |
| Ratio is invariant under sign flip | true | `mirror_covariance` |

The conjunction is overdetermined: the stated 1958 axiomatization cannot have a
finite \(c_2\), an instantaneous \(1/r\) influence, constant three-dimensional
flux, a passive single-pole detector, and a net internal force at once. The
certificate is
[`proofs/kozyrev_conjunction.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/kozyrev_conjunction.py);
the classification is C6 on [the scalar sector](../study/scalar-sector.md).

## What you are seeing

The delay bars grow as the causal speed falls. The flux comparison shows the
conflict between a static \(1/r\) influence and constant three-dimensional flux.
The frame-dragging bar shows how far the claimed weight change is from the
general-relativistic effect. Each row is arithmetic; the conjunction is the
no-go.

## Check

!!! question "Check"
    Each row is a mathematical consequence, not a measurement. What does the
    conjunction establish, and what does it not?

??? note "Answer"
    It establishes that the stated 1958 axioms cannot all hold at once: finite
    \(c_2\), instantaneous \(1/r\) influence, constant three-dimensional flux, a
    passive single-pole detector, and a net internal force are incompatible. It
    does not reconstruct the apparatus, reproduce the claimed effect, or exclude
    every parity-odd model. The surviving steelman is a different, parity-odd
    sector.

## What this establishes

The Kozyrev scalar block is conditional and internally overdetermined. The
arithmetic leaves no room for the claimed effect without changing the axioms.
The surviving steelman is a parity-odd scalar coupled to rotation or entropy, as
described on [the Kozyrev case](../kozyrev/index.md); the 1958 model is not that
sector.

## Static fallback

![Kozyrev arithmetic: finite-speed delays, flux conflict, and frame dragging](../figures/kozyrev_causal.png#only-light)
![Kozyrev arithmetic: finite-speed delays, flux conflict, and frame dragging (dark)](../figures/kozyrev_causal-dark.png#only-dark)

*The delay, flux, and frame-dragging comparisons. Model output, not a
measurement.*

## What it does not show

!!! warning "Model, not measurement"
    This canvas is an arithmetic and consistency check on Kozyrev's linear
    model. It is not a measurement and does not reproduce the claimed effect.

The page does not claim that Kozyrev's effect is real, reconstruct the 1958
apparatus or the later torsion-balance tests, or prove that every parity-odd
model is excluded. The no-gos apply to the stated linear model and a static
three-dimensional field.

## References

- [Kozyrev overview](../kozyrev/index.md)
- [Kozyrev torsion-balance null test](../experiments/kozyrev-torsion-balance.md)
- [Simulation source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/kozyrev_causal.py)

**Previous:** [Lab 13 — The electrogravitic question](electrogravitic-utube.md) · **Next:** [Lab 15 — Horizon identities](holofractal-identities.md)
{: .lab-next }
