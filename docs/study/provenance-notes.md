# Provenance notes: Stargate, the JPRS report, and the uploader item

**Retrieved:** 2026-12-02. **Status:** working memo; negative results are recorded.

This note separates three questions that are easy to conflate:

1. Is the Internet Archive item an official file series?
2. Is the JPRS cybernetics report part of Stargate?
3. Do Stargate program documents discuss scalar/vector potentials?

## 1. The Internet Archive item is uploader-curated

The item
[`Project-Stargate-Scalar-Waves`](https://archive.org/details/Project-Stargate-Scalar-Waves)
has Internet Archive metadata:

- `creator: CIA`
- `collection: opensource`
- `uploader`: an account matching the project owner's name/email pattern
- `description`: "Many documents on Project Stargate and Tesla Scalar Waves
  contain the 'SG' notation next to redactions. Scientist and Researcher Harald
  Kautz states that thoughts themselves are scalar waves."

The `collection: opensource` field and the uploader field show that this is an
**uploader-curated research collection**, not an official CIA file series. The
`creator: CIA` field describes the origin of the underlying records, not the
item's curation. The description's scalar/Kautz sentence is editorial framing;
it is not a document finding.

The repo records `uploader_match: likely_project_owner`,
`item_type: uploader_curated_collection`, and `institutional_link:
not_established` in
[`sources/catalog/archive-items.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sources/catalog/archive-items.yml).
The uploader email is deliberately **not** published.

The Tesla item
[`us-613809`](https://archive.org/details/us-613809) has the same uploader
pattern and is also an uploader-curated collection of 111 patent PDFs. Its
description points to the Wikipedia list of Tesla patents.

The Wikipedia article on Wardenclyffe Tower is catalogued separately as
`wikipedia-wardenclyffe-tower` (T5, tertiary). It documents the 186-ft tower,
the 200 kW generator, the 120-ft ground shaft, and a Colorado Springs
demonstration of lamps lit outside the building. It does not document bulbs
placed in the ground, a measured distance, or named witnesses, and it states
that Tesla "did not scientifically test his theories." The stronger
bulbs-in-ground premise used on [the convergence page](../convergence.md) is
therefore labelled T6, not attributed to this article or to US787412.

## 2. The JPRS report is an official CREST document, not a Stargate file

The linked record
[CIA-RDP82-00850R000200090047-9](https://www.cia.gov/readingroom/document/cia-rdp82-00850r000200090047-9)
is an official CIA CREST reading-room document:

- JPRS ID 9161, *USSR Report: Cybernetics, Computers and Automation Technology*
- FBIS translation, 25 June 1980 (FOUO 11/80), 206 pages
- approved for release 2007/02/08
- contents: Soviet microprocessors, holography, LSI testing, distributed
  computing, programming (LISP, Fortran, ALGOL), databases, automated control
  systems, and related hardware/software topics
- **zero occurrences of "scalar"** in the OCR text

The document is therefore official and public, but it is **not scalar material**
and no file-series evidence currently connects it to Stargate. Its presence in
the uploader item is curation, not proof of an institutional link. The catalog
records `item_inclusion: uploader_curated`, `document_provenance: CIA CREST /
JPRS L/9161`, and `institutional_link: not_established`.

JPRS L/9161 belongs to a general FBIS/JPRS series on Soviet cybernetics and
automation; library records describe the series as continuing the *USSR and
Eastern Europe Scientific Abstracts: Cybernetics, Computers and Automation
Technology* and later becoming *JPRS Report: Science & Technology. USSR.
Computers*. The series is not Stargate-specific.

## 3. What the Stargate documents do say

The corpus analysis in
[`sources/analysis/stargate_concordance.md`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sources/analysis/stargate_concordance.md)
finds 111 "scalar" occurrences across 4 of the 13 primary documents (page-aware counts):

| Document | Classification | Scalar count | What it is |
|---|---|---:|---|
| `CIA-RDP96-00788R001900680014-4` | third-party scalar | 90 | Bearden, *STAR WARS Now!* (1984), pp. 2–41; a third-party paper in the file |
| `CIA-RDP96-00792R000500240001-6` | scalar memo | 15 | "Scalar Waves — Summary Statement," pp. 1–3; program-adjacent claim summary |
| `CIA-RDP96-00789R002700020001-0` | Stargate program | 4 | *Project STAR GATE Research and Peer Review Plan* (1994), pp. 9, 14, 19 |
| `CIA-RDP96-00789R003100080001-9` | Stargate program | 2 | *A Comprehensive Research Plan for Anomalous Mental Phenomena*, pp. 17, 41 |

The two program plans independently list vector/scalar potentials as **candidate
transmission mechanisms** for anomalous cognition. That is the strongest
documentary support for treating the scalar potentials as a channel candidate.
It is interest and hypothesis generation, not a demonstrated channel or a
measurement.
The Tesla references in the corpus are tabulated separately on
[page 7](../maxwell/07-tesla-stargate-scalar-lineage.md): the two plans that list
the potentials do not mention Tesla.

The JPRS report is not part of that documentary chain. The claim that cybernetics
is an "extension" of the scalar principle is currently an **inferential** link
from the uploader's framing; establishing it would require a program document
that cites cybernetics as the control layer, or a file-series record showing the
report was collected for Stargate.

## 4. Negative results and open questions

- No file-series record found that places JPRS L/9161 in a Stargate file.
- No passage in the 13 OCR texts puts "thought" and "scalar" in the same
  immediate context. Zero pages contain both terms, and zero scalar contexts
  contain "thought"; two program plans mention both terms somewhere in the
  document.
- No document states the literal Kautz slogan or the cleaned coupling/encoding;
  the uploader description is the only source for the slogan. See
  [the Stargate hypothesis](../stargate/channel.md).
- No document puts Tesla, scalar, and a mechanism in one citation chain. The
  two plans that list vector/scalar potentials have zero Tesla mentions; the
  Tesla-heavy 1992 memo has zero scalar mentions.
- Bearden's paper is a third-party document included in the file, not a program
  result.
- No Kozyrev occurrence appears in the Stargate corpus. The C10 ledger records
  Kozyrev as `independent_of` Stargate, with no documentary or formal link in
  the primary texts.
- The "SG" notation noted by the uploader has not been independently decoded.
- The local-only `CIA-RDP96-00789R002700140003-5` is image-only and absent from
  the IA item; it is catalogued but not yet text-analysed.
- Page-level citations are available for the 13 IA-matched documents; the
  local-only document remains image-only.

## 5. Method

- Internet Archive metadata API: `https://archive.org/metadata/{identifier}`.
- CIA FOIA reading room record pages and the GPO permanent-access mirror.
- Library catalog records for the JPRS series.
- Local OCR concordance for the 13 primary texts.

When adding a provenance finding, record the URL, retrieval date, and whether the
finding is positive or negative. Do not infer an institutional link from
co-location alone.
