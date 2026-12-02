# Adversarial review: scalarphysics site

**Date:** 2026-12-02
**Scope:** the reader-facing MkDocs site, the browser lab, and the generated
reference layer. Internal report; not published.

## Verdict

The argument pages are strong. The essays, the Maxwell chain, and the Kozyrev
page contain real claims, real numbers, and real turns. The front door and the
reference layer dilute them: the first nav section is contributor process, the
home page is a link hub, ten dossiers repeat the same QLF admonition, and
generated tables are presented as content.

The lab is mechanically careful — requestAnimationFrame, controls, reduced
motion, screen-reader text — but visually it repeats the static PNGs. One
control is outright broken: changing wavelength does not change the rendered
wavelength.

The site also has no supported dark mode. The canvases have slate variables,
but the theme has no palette toggle, the equations are not explicitly
theme-aware, and every static figure is a white PNG.

## Findings

### P0 — the wavelength control is visually inert

`docs/assets/js/demos/transverse-wave.mjs:32` sets the plot span to
`state.lambda * 2`. With the phase \(k z = (2\pi/\lambda)(u\cdot 2\lambda)\),
the wavelength cancels: the canvas always draws exactly two crests. The
readouts change, the picture does not. The Node tests never import a demo
module, so the regression is uncovered.

**Remediation:** fixed `DISPLAY_SPAN = 24`, phase-front spacing derived from
\(\lambda\), crest-count readout, and a Node test asserting 12→2, 8→3, 6→4.

### P0 — contributor process is the front door

`mkdocs.yml:43-47` puts `Methodology` first after Home:
editorial stance, evidence tiers, review checklist, math formatting.
`docs/index.md:6-10` tells a first-time reader to start with those pages.
`docs/methodology/review-checklist.md` and `math-formatting.md` are authoring
rules; they reference internal files such as `claims/status-baseline.yml`,
`lean/Audit.lean`, and `axiom_footprints.expected.json`.

**Remediation:** move the authoring rules to `editorial/` and
`CONTRIBUTING.md`; publish one reader-facing `claims/how-we-grade.md`; remove
`Methodology` from the nav.

### P0 — generated reference is presented as reading material

The nav exposes `formal/proof-registry.md` (~50 rows), `analysis/qlf/crosswalk.md`
(3,953 words), and `tesla/patent-index.md` (111 rows) on the same footing as
the arguments. The proof registry and QLF crosswalk are machine data; the
patent index is a catalog. They are evidence of rigor, not narrative.

**Remediation:** exclude grading, proof registry, QLF index, QLF crosswalk,
pre-registration template, and figures README from the built site; move the
patent index and simulation review to an Appendix.

### P1 — repetition substitutes for emphasis

Measured on the baseline tree:

- 10 verbatim "QLF crosswalk" admonitions in `docs/claims/taxonomy.md`.
- 4 copies of the "four meanings of scalar" table.
- ~8 copies of the 100 MHz / \(4.1\times10^{-7}\) eV calculation.
- 27 occurrences of "toy", 30 of "not a measurement/detection", 28 of
  "upgrade condition".

The repetition reads as hedging. It also buries the strongest numbers.

**Remediation:** one QLF note, one canonical scalar-meaning table in the
glossary, one full Proca calculation in `maxwell/05`, one disclaimer per page.

### P1 — the strongest material is buried

- Tesla's four readings are at
  `docs/essays/0002-tesla-wireless-power.md:112-146`; the home page did not
  surface the 7.8 vs 10.6 Hz gap.
- Whittaker's no-third-mode argument is at
  `docs/essays/0001-whittaker-two-potentials.md:133-151`; the home page led with
  "not a manifesto."
- Kozyrev's 700/2200/2.5 km/s conflict and the 2.47-day delay to 1 AU are at
  `docs/kozyrev/index.md:39-45`; the frame-dragging comparison was only in the
  generated registry.
- Stargate's 111 occurrences / 4 documents / 0 in the JPRS report is at
  `docs/essays/0003-stargate-scalar-thought.md:34-41`; the home page was a link
  list.

**Remediation:** thesis-led home, five case paragraphs with decisive numbers,
new claims/Tesla/experiments landing pages.

### P1 — four simulations had no animation

`docs/figures/simulations.md` marked `tesla_resonator`, `earth_ionosphere`,
`detection_snr`, and `kozyrev_causal` as "diagram only." These are the most
visual topics: resonance, the Schumann cavity, sensitivity, and Kozyrev's
arithmetic.

**Remediation:** add four Canvas 2D demos backed by the existing Python
functions; update the review table so all nine have an animation.

### P2 — missing section landing pages

`docs/claims/`, `docs/tesla/`, and `docs/experiments/` had no `index.md`.
The home page linked `experiments/pre-registration-template.md` as "Experiment
protocols," and the sitemap had no landing pages for those sections.

**Remediation:** add narrative indexes for claims, Tesla, and experiments.

### P2 — no supported dark theme

`mkdocs.yml` had no palette block. `docs/assets/css/lab.css` already defines
`[data-md-color-scheme="slate"]`, and `docs/assets/js/lib/theme.mjs` watches the
scheme, but the toggle was absent. All nine PNGs were white-background
`(255,255,255)` at the corner.

**Remediation:** Material light/dark palette, MathJax `currentColor`, dark
variants of every figure, paired `#only-light` / `#only-dark` images.

### P2 — stale cross-links

Several pages linked `../methodology/...`, `../analysis/qlf/...`, and
`../experiments/pre-registration-template.md`. Moving or excluding those pages
without updating the links would produce 404s on Pages.

**Remediation:** update every inbound link to `claims/how-we-grade.md`,
`experiments/index.md`, or absolute GitHub URLs; add a navigation test and a
built-site link audit.

## What to keep

- `docs/essays/0001`–`0004`: real arguments.
- `docs/maxwell/01`–`05`: the derivation spine.
- `docs/kozyrev/index.md`: the best compact case study.
- `claims/` and the Lean proof layer: rigor, not decoration.
- The lab's accessibility and reduced-motion machinery.

## Acceptance for the remediation

- No contributor or generated page in the public nav or built site.
- A thesis-led home with the five decisive numbers in prose.
- All nine simulations have an animation; wavelength changes the picture.
- Light/dark toggle switches equations, canvases, and figures.
- `mkdocs build --strict`, the link audits, the claim validators, and the
  Python/Node test suites pass.
