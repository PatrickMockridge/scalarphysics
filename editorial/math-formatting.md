# Math formatting

Equations are rendered with a self-hosted MathJax 3.2.2 SVG bundle. There is no
math CDN. The configuration is in
`assets/js/mathjax-config.js`; the bundle is in
`assets/vendor/mathjax/tex-svg-full.js`.

## Delimiters

Use inline math for symbols and short expressions, and display math for a
standalone equation:

```markdown
Inline: \(m_\gamma < 10^{-18}\) eV/\(c^2\).
Display:

\[
\omega^2 = c^2k^2 + \left(\frac{m_\gamma c^2}{\hbar}\right)^2.
\]
```

Do not use `$$`. The site is configured for the `\(...\)` and `\[...\]`
delimiters only.

## Display blocks

Display math must be its own Markdown block:

- put a blank line before `\[`;
- put a blank line after `\]`;
- do not put two display blocks on adjacent lines;
- do not put display math inside a sentence.

Inside a list, use a loose list item and indent the display block four spaces:

```markdown
- **Formalization:** for a Proca mass,

    \[
    \omega^2 = c^2k^2 + \left(\frac{m_\gamma c^2}{\hbar}\right)^2.
    \]

    A longitudinal mode has \(\mathbf E\parallel\mathbf k\).
```

If the blank lines are missing, `pymdownx.arithmatex` can strip the delimiters
and leave raw commands such as `\frac` and `\nabla` as page text.

## Headings

Do not put math in headings. The table of contents and navigation are plain
text and would show the delimiters literally:

```markdown
## 2. Hertz vectors and the F and G construction
```

Keep the math in the body, where it is wrapped in a `.arithmatex` span.

## Tables

A raw `|` inside math in a Markdown table splits the cell before MathJax sees
it. Use `\lvert`, `\rvert`, `\vert`, or `\mid`:

```markdown
| Quantity | Expression |
|---|---|
| Field ratio | \(\lvert E\rvert = c\lvert B\rvert\) |
```

Do not put display math in a table cell.

## Code blocks

Math inside a fenced code block is code, not an equation. If a code example
intentionally contains delimiters, it is not rendered. This page keeps its
examples inside fences for that reason.

## Search snippets

The MkDocs search index is built from pre-JavaScript HTML. `scripts/mkdocs_hooks.py`
runs after the build and converts TeX in search titles and text to readable
plain text, such as `mγ<10⁻¹⁸ eV/c²`. The converter is search-only; it does not
affect the page.

## Audit

Run:

```bash
make audit-math
```

The static audit checks the MathJax config and vendor hash, delimiter and
environment balance, display-math layout, table pipes, unmarked math in
sources and generated content, raw LaTeX in built HTML, and raw math in the
search index. It runs after `mkdocs build --strict` inside `make verify` and in
CI.

A reviewed one-line exception can be marked with:

```markdown
<!-- math-audit: allow -->
```

Do not use the exception for structural failures such as unbalanced delimiters,
raw display commands, or table pipes.
