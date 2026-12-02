# The Stargate channel: a mathematical case study

**Status of this page:** this page adds no claim ID and moves no status. It is a
formal case study that replaces the retired scalar-thought hypothesis. The
documents remain a documentary record; the channel is a model, not a new field.

The Stargate corpus contains scalar vocabulary and program-level interest in
vector/scalar potentials. It does not contain a field equation, a coupling, a
receiver, a decoder, or a noise model. The mathematical question is therefore
not whether a scalar-thought channel is true, but what would have to be
specified for the sentence "thoughts are scalar waves" to define a channel at
all. This is the template the rest of the scalar material now uses: a metaphor
becomes a theorem plus a specification list. The field classification is
[the scalar sector](../study/scalar-sector.md).

## Definitions

A scalar channel is a tuple \((S,\phi,g,h,D,N)\):

- \(S\) is the source (the thought or message);
- \(\phi\) is a scalar field with a field equation and a source \(J_S\);
- \(g\) is the coupling of \(\phi\) to the source and to the receiver;
- \(h\) is the receiver response, a map from field values to a physical signal;
- \(D\) is the decoder, a map from received data to a message estimate;
- \(N\) is the noise model.

The observation is

\[
Y=D\bigl(h(\phi)\bigr)+N .
\]

A field-theoretic version also needs a field equation, for example

\[
(\Box+m^2)\phi=gJ_S ,
\]

and a receiver model such as \(h(\phi)=h_0+\kappa\phi\). Without these objects
the phrase "scalar channel" names a hope, not a model.

## The finite channel

The simplest formal model is a binary symmetric channel with coupling
\(g\in[0,1]\):

\[
P(Y=T\mid S=T)=\frac{1+g}{2},
\qquad
P(Y=T\mid S=F)=\frac{1-g}{2}.
\]

The decoder accuracy at the symmetric prior is

\[
A(g)=\frac{1+g}{2},
\]

and the mutual information is

\[
I(S;Y)=1-H_b\!\left(\frac{1-g}{2}\right),
\]

where \(H_b\) is the binary entropy. At \(g=0\), \(A=1/2\) and \(I=0\): the
channel carries no information and no decoder beats chance. At \(g=1\), the
channel is noiseless and carries one bit per use. The zero-coupling bound is
machine-checked in the host layer and is the formal core of the
[`kautz-thoughts`](../claims/taxonomy.md#kautz-thoughts) claim.

**Proposition 1 (zero coupling).** If \(g=0\), then \(I(S;Y)=0\) and no decoder
has accuracy above chance.

**Proposition 2 (capacity bound).** The binary channel carries at most one bit
per use; its capacity is \(1-H_b((1-g)/2)\), which is zero at \(g=0\) and one
at \(g=1\). A claimed channel with no measured \(g\) has no predicted capacity.

**Proposition 3 (well-posedness).** A field-theoretic channel is specified only
when \((g,h,D,N)\) and the field equation are given. The Stargate corpus gives
none of them; its scalar mentions are vocabulary and program interest, not a
channel specification.

## The corpus as a case

The documentary record is in
[the scalar-potential lineage](../maxwell/07-tesla-stargate-scalar-lineage.md)
and [the provenance notes](../study/provenance-notes.md). The corpus counts are
there; this page does not repeat them. The relevant formal point is negative:
the documents do not supply the tuple above. A document that lists
vector/scalar potentials as a candidate transmission mechanism supplies a
candidate vocabulary, not \(g\), \(h\), \(D\), or \(N\).

The earlier scalar-thought claim treated that vocabulary as a partially
documented candidate mechanism. The claim is retired. The replacement is this
case study: the corpus is evidence about what the program considered, not
evidence about a channel.

## What the channel would need

To turn the case into a model, five things are required:

1. **A field equation** for \(\phi\), with a mass or a stated dispersion.
2. **A coupling** \(g\) to the source \(J_S\) and to the receiver, with units.
3. **A receiver** \(h\) with a measured response and noise.
4. **A decoder** \(D\) and a pre-registered decision rule.
5. **A measured correlate** of the claimed source, not a document count.

A blinded, pre-registered test of the cleaned
[`kautz-thoughts`](../claims/taxonomy.md#kautz-thoughts) channel would supply
(3)–(5). The [`stargate-rv`](../claims/taxonomy.md#stargate-rv) claim remains a
separate statistical question; it does not supply the scalar field.

## Relation to the three-sector ansatz

The three-sector ansatz has a Maxwell sector and two conditional scalar
sectors, \(\phi\) and \(\chi\). The Stargate channel is not a fourth sector. It
can be embedded in the \(\phi\) sector only if the field equation and coupling
are specified; without them it is a formal channel, not a field. This is the
sense in which the convergence page treats the Stargate record as a **case**,
not as a tradition with a new degree of freedom.

## References

- [The scalar-potential lineage](../maxwell/07-tesla-stargate-scalar-lineage.md)
- [Provenance notes](../study/provenance-notes.md)
- [The `kautz-thoughts` claim](../claims/taxonomy.md#kautz-thoughts)
- [The `stargate-rv` claim](../claims/taxonomy.md#stargate-rv)
- [The formal overview](../formal/index.md)
- [The convergence](../convergence.md)
