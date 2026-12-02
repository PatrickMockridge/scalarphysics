# Interactive lab: Stargate evidence ladder

**Companion:** [Stargate as the best-supported organizing hypothesis](../stargate/hypothesis.md)

**Claims touched:** [`kautz-thoughts`](../claims/taxonomy.md#kautz-thoughts),
[`stargate-scalar-thought`](../claims/taxonomy.md#stargate-scalar-thought),
[`stargate-rv`](../claims/taxonomy.md#stargate-rv),
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum)

!!! warning "Toy model, not a measurement"
    This canvas uses editorial likelihood ratios and a finite binary channel.
    It is not a measurement, fit, or detection, and it does not establish a
    scalar-thought channel.

<div class="lab" data-lab="stargate-evidence">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="stargate-evidence-desc">
A resolution ladder for scalar and five other terms, a Bayes-factor audit, a
finite channel curve, and a posterior bar for the scalar-thought channel.
</canvas>
<p id="stargate-evidence-desc" class="sr-only">
On the left, a resolution ladder shows scalar co-occurring with Tesla at the
document, page, and context scales, and with thought, remote viewing, and psi
only at the document scale. The right panel shows the documentary and physical
Bayes factors, a binary channel whose mutual information and decoder accuracy
fall to zero and one half at zero coupling, and the posterior probability of
the scalar-thought channel. The readout states that the documentary evidence
is non-discriminating and that Stargate is the best organizing hypothesis, not
a validated mechanism.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Stargate evidence controls">
<label class="lab-control-row"><input type="checkbox" data-control="null-evidence" checked> Include physical null evidence</label>
<label><span>Prior for the channel</span>
<input type="range" data-control="prior" min="0.01" max="0.99" step="0.01" value="0.5">
<output class="lab-output" data-output="prior"></output>
</label>
<label><span>Coupling g</span>
<input type="range" data-control="coupling" min="0" max="1" step="0.01" value="0.5">
<output class="lab-output" data-output="coupling"></output>
</label>
<div class="lab-buttons">
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>Documentary Bayes factor</th><td data-value="documentary-bf"></td></tr>
<tr><th>Total Bayes factor</th><td data-value="total-bf"></td></tr>
<tr><th>Posterior (channel)</th><td data-value="posterior"></td></tr>
<tr><th>Mutual information</th><td data-value="mutual-information"></td></tr>
<tr><th>Decoder accuracy</th><td data-value="decoder-accuracy"></td></tr>
<tr><th>Thought rung</th><td data-value="thought-rung"></td></tr>
<tr><th>Best organizing hypothesis</th><td data-value="best-organizing"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The equations and static figure below still apply.</p>
<noscript><p>JavaScript is disabled. The static Stargate evidence figure and the equations below still apply.</p></noscript>
</div>

## What the demo computes

The audit starts from a prior probability for the scalar-thought channel and a
set of editorial Bayes factors. The posterior is

\[
P(H_1\mid E)=\frac{P(E\mid H_1)P(H_1)}
{P(E\mid H_1)P(H_1)+P(E\mid H_0)P(H_0)}.
\]

The total Bayes factor is the product of the evidence items:

\[
B=\prod_k\frac{P(E_k\mid H_1)}{P(E_k\mid H_0)}.
\]

The channel is the finite binary toy model. With coupling \(g\),

\[
P(Y=T)=\frac{1+g}{2},\qquad
A(g)=\frac{1+g}{2},\qquad
I(T;Y)=1-H_b\left(\frac{1-g}{2}\right).
\]

At \(g=0\), the mutual information is zero and every deterministic decoder is
at chance. The resolution ladder counts where scalar co-occurs with another
term: at document, page, or scalar-context scale. The committed corpus reaches
the document rung for scalar and thought, but not the page or context rung.

## What it does not show

- No measurement of a scalar-thought channel.
- No fitted likelihood ratio; the Bayes factors are editorial assumptions with
  ranges.
- No claim that a document states the Kautz thesis or the cleaned coupling.
- No claim that the channel is real because the posterior moves.
- No claim that Stargate validated remote viewing.

## Try this

1. Set the coupling to zero. The mutual information falls to zero and the
   decoder accuracy falls to one half; the readout says the channel is at
   chance.
2. Set the coupling to one. The mutual information and decoder accuracy reach
   one; the channel is noiseless, but the corpus still supplies no measured
   coupling.
3. Uncheck "Include physical null evidence." The posterior rises, because the
   physical nulls are doing most of the evidential work. The documentary
   evidence alone is weak, not decisive.
4. Move the prior. The posterior moves with it, but the ordering of the
   organizing hypotheses does not: Stargate remains the best-supported
   formulation, not a validated mechanism.

## Static fallback

![Resolution ladder, Bayes audit, channel, and organizing rubric](../figures/stargate_evidence.png#only-light)
![Resolution ladder, Bayes audit, channel, and organizing rubric (dark)](../figures/stargate_evidence-dark.png#only-dark)

*The PNG is the reproducible static record; the canvas is an illustration, not a
measurement.*

## References

- [Stargate as the best-supported organizing hypothesis](../stargate/hypothesis.md)
- [The Stargate scalar-thought hypothesis](../essays/0003-stargate-scalar-thought.md)
- [The claim taxonomy](../claims/taxonomy.md#kautz-thoughts)
- [Scalar hypotheses: what the formal layer can say](../formal/scalar-hypotheses.md)
- [Stargate evidence source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/stargate_evidence.py)
- [Interactive lab overview](index.md)
