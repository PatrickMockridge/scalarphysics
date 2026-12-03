# Review checklist

Use this before adding or editing a claim, source note, or simulation result.

## Claim

- [ ] The strongest version of the claim is stated before any criticism.
- [ ] "The source says" and "the editor assesses" are visually separated.
- [ ] The claim is formalized, or the reason it cannot be is recorded.
- [ ] A predicted signature is stated, not just a general possibility.
- [ ] The strongest known constraint is cited with a source and, where possible,
      a number.
- [ ] A feasible test or null test is described.
- [ ] The evidence tier and status are assigned.
- [ ] An upgrade condition is stated: what result would change the status?
- [ ] The word "scalar" is disambiguated (potential, longitudinal mode, claim,
      weapon advocacy).

## Source

- [ ] The source ID exists in `sources/catalog/`.
- [ ] The canonical URL and archive identifier are recorded.
- [ ] The license/copyright status and jurisdiction caveat are recorded.
- [ ] Page numbers are given for quotations.
- [ ] OCR is marked as OCR; quotations are checked against the page image where
      possible.
- [ ] No large PDF or OCR dump is committed.
- [ ] No excerpt is taken from Whittaker vol. 2.

## Simulation

- [ ] The module docstring states equations, units, and assumptions.
- [ ] The result is labelled a toy model, not a measurement.
- [ ] A test checks the claimed numerical property.
- [ ] The figure caption says what is plotted and what is not.
- [ ] No parameter is tuned to produce a preferred conclusion without disclosure.

## QLF crosswalk

- [ ] The QLF source is treated as T3 structural elucidation only, never as
      empirical evidence.
- [ ] The QLF source ID does not appear in a claim's empirical `**Sources:**`
      line.
- [ ] Every crosswalk entry has `empirical_status_effect: none`.
- [ ] A QLF result graded `F` is in both `QLF_AxiomAudit.lean` and
      `axiom_footprints.expected.json`; otherwise it is `F-CANDIDATE`.
- [ ] A `:= rfl` result is graded `READING`, not a derivation.
- [ ] A `CLOSED` physical bridge has a QLF claim record and a `TESTED` strange
      loop.
- [ ] The \(\Omega_\Lambda=\log 2\) retraction, the missing Maxwell claim record, and the
      definitional mass/polarization results are recorded as caveats where
      relevant.
- [ ] The frozen `claims/status-baseline.yml` is unchanged by the crosswalk.

## Host proof

- [ ] The theorem names a model and lists every assumption.
- [ ] `F` is used only for a `STANDARD` or `SOURCE_ARITHMETIC` model with an
      exact audited footprint; otherwise use `F-CANDIDATE`.
- [ ] `READING` is used for definitional identities, not derivations.
- [ ] `N` is used for Python certificates; they are not proofs.
- [ ] The theorem is in `lean/Audit.lean` and
      `lean/axiom_footprints.expected.json`.
- [ ] No `sorry`, `admit`, new `axiom`, or `native_decide`.
- [ ] `empirical_status_effect` is `none`; no status or tier changes.
- [ ] The docs state the theorem's scope and what it does not prove.

## Kozyrev

- [ ] The 1958, 1967, and 1971 texts are not merged into one bibliographic
      record.
- [ ] `c_2` is reported with its source value and uncertainty, and the
      \(700\) km/s, \(550\) km/s, and \(2200\) km/s values are distinguished.
- [ ] The gyroscope nulls and the 1960 Academy commission are cited.
- [ ] "Time density" is marked as prose, not as a field equation.
- [ ] Kozyrev mirrors are attributed to Kaznacheyev, not Kozyrev.
- [ ] The overall status remains `unsupported`; a reconstruction does not
      upgrade it.

## Math formatting

- [ ] `make audit-math` passes.
- [ ] Display math is isolated with blank lines before and after it.
- [ ] Math in table cells uses `\lvert`/`\rvert`, never a raw pipe.
- [ ] No math in headings or navigation labels.

See [Math formatting](math-formatting.md).

## Style

- [ ] Prose follows [the style guide](style-guide.md): Oxford British spelling,
      ASCII quotes, 80-column prose, and no trailing whitespace.
- [ ] `make style` passes.

## Tone

- [ ] No motive attribution.
- [ ] No "both sides" framing where the evidence is one-sided.
- [ ] No credulity: an interesting claim is not accepted because it is interesting.
- [ ] No dismissal: an unconventional claim is not rejected because it is unconventional.
