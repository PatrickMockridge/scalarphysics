# Scalar Physics

**Scalar potentials, aether history, Tesla, and the scalar-wave question.**

This is a source-grounded research repository. It explores three bodies of
material:

1. the CIA "Project Stargate" document collection and the claim that Stargate
   framed thoughts as scalar phenomena, making remote viewing possible and
   cybernetics an extension of the same principle;
2. E. T. Whittaker's *A History of the Theories of Aether and Electricity* and
   his 1903/1904 papers on representing the electromagnetic field with two
   scalar potentials; and
3. Nikola Tesla's patents and inventions, especially resonant wireless power.

The [opening summary](docs/index.md) states the question and the route without
the conclusions; [the conclusions](docs/conclusions.md) state what the argument
establishes and link back to the sections that establish each result.

The [Maxwell foundations](docs/maxwell/index.md) section supplies the
derivation chain that connects them: Maxwell's 1865 equations, the
Heaviside–Hertz reformulation, gauge freedom, Whittaker's two scalars, and the
Proca longitudinal-mode bound. It also separates the equations from the
application: the vacuum plane-wave problem is one regime among several, and
[the Tesla thread](docs/maxwell/06-the-tesla-thread.md) follows the application
Tesla pursued through the 1895 lab fire and the 1904 Wardenclyffe funding
collapse, and
[the scalar-potential lineage](docs/maxwell/07-tesla-stargate-scalar-lineage.md)
traces how later scalar-wave and Stargate literature took up Tesla's
earth-current vocabulary. [The Stargate channel case](docs/stargate/channel.md)
states the formal conditions a scalar channel would need and shows that the
corpus supplies neither the coupling, the receiver, nor the decoder. It is a
case study, not an organizing hypothesis or a validated mechanism.

The editorial stance is **sympathetic exploration**. Each claim is steelmanned,
formalized, and turned into a predicted signature before the known constraints
and a feasible test are recorded. "The source says X" is kept distinct from
"the editor assesses X." No claim is accepted because it is interesting, and
none is rejected because it is unconventional. The contributor rules live in
[CONTRIBUTING.md](CONTRIBUTING.md) and `editorial/`; the reader-facing summary is
[How claims are judged](docs/claims/how-we-grade.md).

## What this repository is not

It is not a claim of a scalar-wave detection, free energy, antigravity, or
successful remote viewing. It is not affiliated with the CIA, the former
Project Stargate program, the Tesla estate, or any claimant. It does not
redistribute large scans or Whittaker vol. 2.

## Evidence legend

| Tier | Meaning |
|---|---|
| T0 | Primary artifact: patent, paper, CIA record. Establishes what the source says, not whether it is true. |
| T1 | Established or replicated physics. |
| T2 | Peer-reviewed single result. |
| T3 | Preprint or conference result. |
| T4 | Government or grey literature. |
| T5 | Secondary or advocacy source. |
| T6 | Anecdote or unsourced claim. |

Status vocabulary: `established`, `supported`, `contested`, `unsupported`,
`unsubstantiated`, `no reliable evidence`.

## Map

| Path | Contents |
|---|---|
| `docs/start-here.md` | The vocabulary, the six-date chronology, and the route map through Parts I–IV |
| `docs/maxwell/` | Maxwell 1865 → Heaviside/Hertz → gauge → Whittaker → Proca; framework versus application; the Tesla thread and the scalar-potential lineage |
| `docs/convergence.md` | The cavity-response synthesis: one exact-to-lumped, passive, and KMS response function; the Whittaker, Tesla, Kozyrev, Stargate, and horizon records as parameter regimes; the conditional three-sector integration and the near-tower earth-return anchor |
| `docs/study/generous-case.md` | The strongest conditional proof: what the records become if the named bridges were verified, with each premise labelled as a hypothesis |
| `docs/study/generous-world.md` | The positive scenario: what would change in energy, time, relativity, and travel if the generous case's premises were verified |
| `docs/open-questions.md` | The open-problem ledger: what is settled, the ten open gaps, the eight necessary conditions, and what would close each |
| `docs/conclusions.md` | The reader-facing tail: conclusions by status, implications by domain, the conditional case, and the backward map to where each result was established |
| `docs/stargate/channel.md` | The formal channel case: source, field, coupling, receiver, decoder, capacity bounds, and the corpus's missing parameters |
| `docs/lab/` | The guided lab course: interactive Canvas models and computational reports; illustrations, not measurements |
| `docs/assets/js/lib/physics.mjs` | Pure browser formulas used by the lab; parity-tested against `sims/` |
| `docs/assets/vendor/mathjax/` | Self-hosted MathJax 3.2.2 SVG bundle (Apache-2.0) and its license |
| `editorial/` | Contributor-only editorial stance, review checklist, style guide, math-formatting rules, and evidence tiers; not published |
| `docs/claims/how-we-grade.md` | Reader-facing tiers, status vocabulary, and upgrade conditions |
| `docs/essays/0001-whittaker-two-potentials.md` | The two-scalar representation and why it is not scalar radiation |
| `docs/essays/0002-tesla-wireless-power.md` | Tesla's patents, near-field power, earth resonance, and the archive-item correction |
| `docs/claims/index.md` | Ten claims, the strongest version of each, and the decisive number |
| `docs/claims/taxonomy.md` | Claim matrix and dossiers with evidence tiers and tests |
| `claims/` | Typed claim ledger, frozen status baseline, constants, and the pinned QLF crosswalk |
| `lean/` | Host Lean 4 + Mathlib proof package, axiom audit, and pinned manifest |
| `claims/proof-registry.yml` | Canonical theorem/certificate registry with model tags and grades |
| `claims/universal-gap-map.yml` | Universal-closure gap ledger: necessary conditions, ten gaps, QLF verdicts, and non-claims |
| `docs/formal/` | Machine-checked EM, scalar, Kozyrev, and limits |
| `docs/kozyrev/` | Kozyrev overview, claims, sources, and reception |
| `docs/study/` | Glossary, timeline, Whittaker reading plan, 12-week study guide |
| `docs/tesla/patent-index.md` | Generated index of the 111 local Tesla patents (appendix) |
| `sources/catalog/` | Source metadata, licenses, hashes, and relevance notes |
| `sources/analysis/` | Generated Stargate corpus concordance and provenance triage |
| `scripts/` | Fetch, validate, checksum, patent-index, and corpus-analysis tools |
| `sims/` | Reproducible physics simulations (including the cavity response, the Kozyrev arithmetic/no-go checks, the convergence summary, the Stargate evidence audit, the thread integration model, the waterspout, and the electrogravitic U-tube) |

## Quickstart

```bash
uv sync
git submodule update --init --recursive   # pinned QLF checkout for the crosswalk
uv run pytest -q
uv run python scripts/validate_catalog.py
uv run python scripts/fetch_sources.py --list
uv run mkdocs serve        # optional local site
```

Dry-run is the default for every source operation. Nothing is downloaded
without `--download`. Text derivatives, not scans, are the default profile.

Useful commands:

```bash
make test
make catalog
make claims
make claims-render
make gaps
make gaps-render
make proofs-render
make audit-math
make style
make lean-setup
make lean-build
make lean-audit
make lean-verify
make qlf-init
make patents
make stargate
make sims
make figures
make lab-fixtures
make test-js
make checksums
make verify
```

## Source policy

- Links, metadata, checksums, and short public-domain excerpts only.
- No PDFs or large OCR dumps in git.
- Tesla patents and US government documents are public domain in the US; the
  catalog records provenance and jurisdiction caveats.
- The Quantum Logical Framework is an MIT-licensed git submodule pinned at
  `69f6ae2`. It is catalogued as a T3 structural-elucidation source, not
  empirical evidence; its physical bridges are `B-OPEN`.
- Host proofs use Lean 4.34.0-rc1 and the Mathlib revision pinned in
  `lean/lake-manifest.json`. QLF is not imported or built by the host package.
  The Lean CI job is authoritative; `make verify` remains Python/MkDocs-only.
- Kozyrev primary texts are link-only. The 1958, 1967, and 1971 publications
  are distinct; no text is mirrored. See `sources/catalog/kozyrev.yml`.
- MathJax 3.2.2 is self-hosted under `docs/assets/vendor/mathjax/`
  (Apache-2.0). There is no external math CDN; the site renders equations
  offline.
- Whittaker vol. 1 (1910) is US public domain; short excerpts only.
- Whittaker vol. 2 (1951/53) is link-only. No text or excerpt is included.
- Maxwell (1865, 1873), Heaviside (1892, 1893), and Hertz (1893) are pre-1929
  and US public domain; they are link-only here, with short excerpts where
  noted.
- Tesla, "The True Wireless" (1919) is US public domain; the linked Wikisource
  transcription is CC BY-SA 4.0, and only short passages are quoted.
- Internet Archive Public Domain Marks are uploader assertions, not legal
  determinations.
- The Wikipedia list of Tesla patents is used as a secondary metadata source
  (CC BY-SA 4.0, attributed in `NOTICE.md`); the underlying patent facts are
  public domain.

See `NOTICE.md` for the full provenance table.

## A note on the cited archive items

Three source corrections are built into the catalog:

- The Internet Archive item `us-613809` is **not** a single patent. It is a
  111-PDF Tesla patent bundle; `US334823` (a commutator patent) and `US613809`
  (wireless remote control) are distinct documents.
- The 206-page `CIA-RDP82-00850R000200090047-9` in the Stargate item is a 1980
  JPRS report on Soviet cybernetics, computers, and automation. Its OCR contains
  zero occurrences of "scalar." Several other Stargate-adjacent documents do
  mention vector/scalar potentials as candidate transmission mechanisms, and a
  separate program-adjacent memo summarizes scalar-wave claims. The
  scalar/thought framing also appears in the uploader's item description,
  including a claim attributed to Harald Kautz. The IA item is uploader-curated,
  not an official CIA file series; see
  [`docs/study/provenance-notes.md`](docs/study/provenance-notes.md). The
  repository treats the scalar-thought proposal as a retired hypothesis and
  replaces it with the formal channel case in
  [`docs/stargate/channel.md`](docs/stargate/channel.md).
- Tesla's checked texts do not supply the scalar vocabulary: the 1919 article
  uses "scalar" zero times and "non-Hertzian" zero times. Tesla is cited heavily
  in Bearden's third-party paper and a 1992 memo about Tesla's estate, but zero
  times in the two program plans that list vector/scalar potentials. See
  [`docs/maxwell/07-tesla-stargate-scalar-lineage.md`](docs/maxwell/07-tesla-stargate-scalar-lineage.md).

## Licensing

Original prose and figures: CC BY 4.0 (`LICENSE`). Code and simulations: MIT
(`LICENSE-CODE`). Catalog metadata: CC0 1.0. Third-party material retains its
own status; see `NOTICE.md`.

## Status

Milestone 2 (evidence hardening):

- page-aware Stargate concordance and provenance notes;
- committed CIA/Tesla excerpts with page cites;
- all 111 Tesla titles resolved through curated, Wikipedia-list, or Google
  Patents metadata; dates are filled where available and `needs_review` flags
  mark the 35 records with a missing filing or grant date;
- full F+G Whittaker reconstruction and superposition tests;
- claim/source validator, experiment protocols, and evidence map;
- a Maxwell-to-scalar foundations section with gauge-invariance and TE/TM
  decomposition checks;
- an embedded guided lab course with nine Canvas 2D models and eight
  computational reports (including Tesla, Schumann, detection-SNR, Kozyrev
  consistency, the convergence ledger, the earth-return anchor, and the
  electrogravitic U-tube), Python-generated parity fixtures, a
  wavelength-domain regression test, and a light/dark theme;
- a convergence synthesis page and figure comparing the Whittaker, Tesla,
  Kozyrev, and Stargate records without adding a claim, plus a conditional
  three-sector integration and a near-tower earth-return anchor;
- a typed claim ledger, a frozen status baseline, and a per-claim QLF physics
  crosswalk that grades formal results without changing empirical status;
- a host Lean 4 + Mathlib proof layer with an exact `#print axioms` audit, a
  proof registry, Python certificates, and a new canonical Kozyrev claim
  (`kozyrev-causal-mechanics`, `unsupported` / `primary_effect_falsified`);
- a prose style guide, a mechanical style audit, and a pinned `ruff format`
  check in CI;
- figure, checksum, and CI automation.

MkDocs Material remains the final presentation step; the Markdown structure is
already site-ready.
