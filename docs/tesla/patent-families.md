# Tesla patent families: a first-pass classification

**Source:** the 111 local PDFs in `~/Downloads/Tesla Patents/`, catalogued in
[`sources/catalog/tesla-patents.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sources/catalog/tesla-patents.yml)
and indexed in [the generated patent index](patent-index.md).

The family labels are heuristic, derived from patent titles by
`scripts/build_patent_index.py`. They are a navigation aid, not a claim about
what each patent demonstrates. Read the claim text before drawing conclusions.

| Family | Count | Representative patents |
|---|---:|---|
| `ac-motor` | 24 | US381968, US382279, US416193, US454622 |
| `wireless-power` | 22 | US645576, US649621, US685953, US787412, US1119732 |
| `dynamo` | 13 | US334823, US336961, US359748, US382845 |
| `control-signaling` | 11 | US613809, US723188, US725605 |
| `lighting` | 7 | US335786, US335787, US454622 |
| `sensor-measurement` | 6 | US1209359, US1274816, US1402025 |
| `turbine` | 2 | US1061142, US1061206 |
| `radiant-energy` | 2 | US685957, US685958 |
| `aviation` | 2 | US1655113, US1655114 |
| `other` | 22 | patents not matched by the keyword rules |

## What the families show

For a patent-by-patent map of the physical regimes — and of what each patent does
not demonstrate — see [the Tesla thread](../maxwell/06-the-tesla-thread.md).

- **AC motors and polyphase power** are the strongest, most clearly demonstrated
  engineering cluster.
- **Wireless power / resonance** is a real cluster, but the patents range from
  Tesla-coil apparatus to earth-resonance claims. The claims are not all equally
  evidenced; see [the wireless-power essay](../essays/0002-tesla-wireless-power.md).
- **Dynamos, regulators, and commutators** are early engineering work; US334823
  is the patent that gets confused with US613809.
- **Control and signaling** includes the demonstrated radio remote-control
  patent US613809.
- **Radiant energy** patents describe conversion claims; the patent language is
  broader than any demonstrated efficiency.
- **Aviation** patents are often misread as antigravity claims; they describe
  VTOL aircraft, not a gravity-control mechanism.

## Caveats

- The counts depend on the classifier's keyword rules; the `other` bucket needs
  manual review.
- A family assignment is not a claim summary. Use
  [`sources/excerpts/tesla/`](https://github.com/PatrickMockridge/scalarphysics/tree/main/sources/excerpts/tesla/) for the checked
  claim excerpts.
- Filing dates are missing for some older patents; the generated index shows
  `?` and the YAML records `needs_review` where metadata is incomplete.
- Titles come from curated overrides, the Wikipedia list, or Google Patents;
  the confidence column in [the index](patent-index.md) records the source.
