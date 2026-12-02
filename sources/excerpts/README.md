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
