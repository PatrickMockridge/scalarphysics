# Interactive lab: Kozyrev consistency

**Companion:** [Nikolai Kozyrev: causal mechanics and the time-density claim](../kozyrev/index.md)

**Claims touched:** [`kozyrev-causal-mechanics`](../claims/taxonomy.md#kozyrev-causal-mechanics)

!!! warning "Toy model, not a measurement"
    This canvas is an arithmetic and consistency check on Kozyrev's linear
    model. It is not a measurement and does not reproduce the claimed effect.

<div class="lab" data-lab="kozyrev-consistency">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="kc-desc">
A rotating gyroscope, finite-c2 delay bars, and the 1/r versus 1/r² contradiction.
</canvas>
<p id="kc-desc" class="sr-only">
A rotating gyroscope with an axial force arrow, delay bars for one astronomical
unit and Sirius, and a comparison of the claimed inverse-first-power influence
with the inverse-square flux of a static three-dimensional field. The lower panel
compares the claimed weight change with frame dragging.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Kozyrev consistency controls">
<label>Causal speed c₂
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

## What the demo computes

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

## The conjunction

The five consistency rows compose into one conditional no-go. Each row is a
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

## What it does not show

- No claim that Kozyrev's effect is real.
- No reconstruction of the 1958 apparatus or the later torsion-balance tests.
- No proof that every possible parity-odd model is excluded; the no-gos apply to
  the stated linear model and a static 3D field.

## Try this

1. Start at 700 km/s. The delay to 1 AU is 2.47 days, not zero.
2. Press 2200 km/s. The delay falls but the force ratio changes; the value is a
   different normalization, not a second measurement.
3. Press 2.5 km/s. The delay to Sirius becomes about a million years and the
   force ratio rises above the claimed \(10^{-5}\).
4. Compare the claimed weight change with frame dragging. The gap is the reason
   the effect is not a disguised general-relativistic one.

## References

- [Kozyrev overview](../kozyrev/index.md)
- [Kozyrev torsion-balance null test](../experiments/kozyrev-torsion-balance.md)
- [Simulation source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/kozyrev_causal.py)
