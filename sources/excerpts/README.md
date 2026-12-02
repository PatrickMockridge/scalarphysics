# Excerpt policy

Excerpts are short (target under 300 words), public-domain quotations with a
provenance header. No excerpt is taken from Whittaker vol. 2.

Header format:

```yaml
source_id: tesla-us613809
canonical_url: https://patents.google.com/patent/US613809A/en
pages: "1"
license: public_domain
retrieved: "2026-12-02"
excerptor: patrickmockridge
note: "Claim 1, verified against the page image."
```

Rules:

- Quote only what the source says; do not silently correct OCR.
- Record page numbers and the archive file used.
- If the OCR is uncertain, add `ocr_uncertain: true` and do not present the
  quotation as authoritative.
- Keep excerpts under 300 words.
- Prefer paraphrase plus citation when the exact wording is not needed.
- Do not excerpt third-party copyrighted material. The Bearden paper in
  `CIA-RDP96-00788R001900680014-4` is third-party and asserts copyright; the
  essay quotes only a short phrase for identification and criticism.

## Current excerpts

- `cia/` — six short quotations from the 1994 research plan, the comprehensive
  research plan, and the "Scalar Waves" memo. All are US government documents;
  page text is OCR and is marked `ocr_uncertain: true`.
- `tesla/` — claim 1 from US613809, US787412, US1119732, and US685957. The
  first three are extracted from the local patent PDFs with `pdftotext`; the
  US685957 PDF is image-only, so its claim text comes from the Google Patents
  transcription. Page-image verification is still pending, so the headers say
  `ocr_uncertain: true`.
- `tesla-history/` — four short public-domain quotations: Tesla's 1893
  earth-resonance proposal (p. 347), the 1900 *Century* "World System"
  statement (pp. 193–194), Tesla's 1919 earth-current statement (pp. 28–30,
  61–63, 87), and Maxwell's 1865 "matter in motion" passage (p. 460). The
  Tesla excerpts are from Internet Archive OCR or a Wikisource transcription
  and remain `ocr_uncertain: true` pending page-image checks.
- `heaviside/` — Heaviside's 1893 preface statement of the duplex/field-first
  method (pp. vi–vii), from Internet Archive OCR; `ocr_uncertain: true`
  pending a page-image check.
- `whittaker/` — empty; short quotations from the public-domain 1910 volume may
  be added with page numbers.
