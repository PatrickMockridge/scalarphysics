# Ten claims, one question

The claims in this repository are variations on one question: when a document or
a theory invokes a "scalar," does the mathematics leave a door open for a new
physical effect, or does it describe the two transverse polarizations of
ordinary electromagnetism in a different notation?

The statuses are deliberately conservative. The interesting part is the
argument and the number that decides it.

## The claims

**[`helmholtz-scalar-cavity`](taxonomy.md#helmholtz-scalar-cavity).** The
organizing mathematical claim: a linear scalar cavity has one response
function. Its poles satisfy \(\kappa L\tan(\kappa L)=\alpha\); its lumped
frequency is \(\omega_0^2=c^2\mu^2+c^2S/(LV)\); its passive face is
contractive; its thermal face is KMS. The four scalar objects are distinct
pole types, and the four traditions are parameter regimes of the same
response. Status: established mathematics. The physical bridge remains open.
See [the cavity-response study](../study/helmholtz-response.md).

**[`whittaker-decomposition`](taxonomy.md#whittaker-decomposition).** Every
source-free electromagnetic field admits an exact two-scalar Hertz
representation. The steelman is true and the strongest version is a theorem:
two scalars encode two transverse polarizations. The catch is that the theorem
does not add a third mode. Status: established mathematics.

**[`light-scalar-field`](taxonomy.md#light-scalar-field).** A new light scalar
could couple to electromagnetism or matter. This is legitimate dark-sector
physics, not automatically pseudoscience, but the parameter space is tightly
constrained by CAST, ADMX, torsion-balance, and Casimir experiments. No
detection to date.

**[`longitudinal-vacuum`](taxonomy.md#longitudinal-vacuum).** A vacuum
longitudinal electromagnetic mode would require a Proca mass or Lorentz
violation. The photon-mass bound is \(m_\gamma < 10^{-18}\) eV/\(c^2\); a
100 MHz mode would need about \(4.1 \times 10^{-7}\) eV/\(c^2\), eleven orders
above it.

**[`tesla-non-hertzian`](taxonomy.md#tesla-non-hertzian).** Tesla built real
polyphase, resonant, and high-frequency equipment. The conventional readings of
"earth resonance" are near-field coupling, ground return, and ELF cavity modes.
The strong reading is a longitudinal vacuum mode, and no patent or demonstration
in this corpus shows its signature. The history is on
[the Tesla thread](../maxwell/06-the-tesla-thread.md); the technical case is on
[the Tesla case](../tesla/index.md); the later attribution is on
[the lineage page](../maxwell/07-tesla-stargate-scalar-lineage.md).

**[`stargate-rv`](taxonomy.md#stargate-rv).** The program reported statistical
anomalies, but the evidence is contested and has not survived controls. The
steelman is a funded program with a positive internal result; the constraint is
that later blinded replications did not establish the effect.

**[`kautz-thoughts`](taxonomy.md#kautz-thoughts).** The literal slogan that
thoughts are scalar waves has no field equation, coupling, or encoding. It is
restated in place as a neural scalar-field channel: specify the field, the
coupling, the receiver, the decoder, and the noise model, then test whether a
blinded held-out decoder beats chance. The status stays `unsubstantiated` (T6).
See [the Stargate channel case](../stargate/channel.md).

**[`zero-point-extraction`](taxonomy.md#zero-point-extraction).** Casimir and
Lamb effects are real. Extracting net work from the vacuum is not. A passive
finite-dimensional system cannot return more work than it stores, and the
proposed extraction schemes have not survived calorimetry and replication.

**[`electrogravitics`](taxonomy.md#electrogravitics).** Asymmetric capacitors
produce thrust, but the measured thrust is consistent with ion wind. No
experiment in this corpus shows a gravity-like force that survives vacuum and
field reversal.

**[`kozyrev-causal-mechanics`](taxonomy.md#kozyrev-causal-mechanics).** Kozyrev
proposed a pseudo-scalar "course of time" coupled to rotation. The arithmetic is
internally inconsistent: 700, 2200, and 2.5 km/s cannot all come from the same
formula, and a finite \(c_2\) contradicts the claimed instantaneous \(1/r\)
influence. The laboratory effect has no reliable evidence and the primary
gyroscope claim is falsified.

## How to read the labels

The tier describes the source; the status describes the claim after assessment.
A T0 patent establishes what Tesla claimed, not that the device worked as
described. The full rubric is in [How claims are judged](how-we-grade.md); the
compact vocabulary is in [Start here](../start-here.md).

Formal context is machine-readable in
[`claims/qlf-crosswalk.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/claims/qlf-crosswalk.yml)
and the host proof registry. No formal result changes an empirical status.

## What this unlocks

Ten claims, one question, and a status for each. The next pages turn the claims
into test designs and formal results: [the experiments](../experiments/index.md)
state what would decide each one, and [the formal layer](../formal/index.md)
records what is machine-checked. The [open questions](../open-questions.md) page
collects what none of them closes, and [the generous case](../study/generous-case.md)
states the strongest conditional theorem if those gaps were closed. The
generous case is a sensitivity analysis; it moves no status.

The full dossiers, with steelman, formalization, signature, constraints, test,
and upgrade condition, are in [the claim taxonomy](taxonomy.md).
