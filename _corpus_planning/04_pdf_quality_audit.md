# PDF Quality Audit

`tools/audit_pdf_quality.py` scans every `*.pdf` in the corpus and rates
it on extractable text density. The goal is to catch image-only scans
and PDFs with broken OCR layers **before** they enter the hypergraph
pipeline — every paraphrased card cites page numbers, so a PDF whose
text layer doesn't extract is unusable.

## When to run it

- After bulk-fetching a new batch of books (e.g. a fresh Anna's
  Archive download dump in `CFA_Program_Curriculum/`).
- Before kicking off a card-seeding pass on a folder you have not
  audited yet.
- As a sanity check whenever a citation page-number lookup fails.

## How to run it

From the repo root:

```bash
# Audit the entire corpus (default: scans everything under `.`):
uv run python tools/audit_pdf_quality.py

# Audit a single folder:
uv run python tools/audit_pdf_quality.py 06_Fixed_Income_and_Credit

# Audit several folders at once:
uv run python tools/audit_pdf_quality.py 02_Economics 05_Equity

# Audit a specific file:
uv run python tools/audit_pdf_quality.py 06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf

# Stricter threshold (default flags <200 chars/page; this flags <400):
uv run python tools/audit_pdf_quality.py --threshold 400

# Show Producer / Creator metadata for every PDF (helps diagnose where a bad
# scan came from — DuXiu/SuperStar = Chinese library scan, ScanGear = Canon
# scanner, etc.):
uv run python tools/audit_pdf_quality.py --verbose

# Add a one-off exclude on top of the defaults (which already skip
# .venv, .git, __pycache__, node_modules, tests/fixtures):
uv run python tools/audit_pdf_quality.py --exclude '*/draft/*'
```

The audit takes well under a minute on the full ~25-book corpus.

## What the ratings mean

| Rating | Chars-per-page | Action |
|--------|---------------:|--------|
| `SCAN` | < 50           | **Replace.** No usable text layer. Cards cannot cite this PDF. |
| `POOR` | < 200          | Investigate. Likely partial scan, math-heavy with broken glyphs, or two-column layout that confuses pdftotext. |
| `OK`   | < 800          | Usable. Common for math-heavy textbooks (the equations don't extract but surrounding prose does). |
| `GOOD` | ≥ 800          | Healthy text-based PDF. Typical CFA-level finance/econ book scores 1200–2400. |
| `ERR`  | —              | `pdfinfo` failed: encrypted, corrupt, or non-PDF. |

## Exit codes

- `0` — every scanned PDF rated `OK` or `GOOD`.
- `1` — at least one PDF rated `SCAN`, `ERR`, or below the
  `--threshold`. Flagged paths are printed at the end with their
  `pdfinfo` metadata so you can attribute the bad scan and decide
  where to source the replacement.
- `2` — usage error (missing `pdfinfo` / `pdftotext`, unreadable
  path).

This makes the tool safe to wire into a pre-commit hook or a CI step
that gates new corpus additions.

## How it works (one paragraph)

For each PDF the tool calls `pdfinfo` for the page count, picks a
sample window from the middle 60% of the body (capped at
`--max-sample` pages, default 30), runs `pdftotext -f START -l END`,
counts non-whitespace characters, and divides by the sample span.
Sampling the middle of the document deliberately skips front matter
(which is often vector text even on otherwise-scanned books) and back
matter (indexes, blank pages). All thresholds and the sample size are
CLI flags so the heuristic is easy to recalibrate as the corpus grows.

## Replacing a flagged PDF

When a flag fires, the verbose `Producer` / `Creator` metadata is
usually enough to tell you why:

- `Producer: DuXiu/SuperStar` → Chinese library digitization scan;
  almost always 200 ppi grayscale jbig2 with no OCR. Find the
  publisher's electronic edition (Springer, Wiley, etc.) by DOI.
- `Producer: Adobe Acrobat ... Paper Capture` → an OCR pass *was*
  attempted but produced an empty or invisible text layer. Same
  remedy: prefer the publisher edition.
- `Creator: <vendor> ScanGear` → consumer scanner output. Replace.

The publisher's vector PDF is the canonical fix; Anna's Archive will
typically have it under the DOI rather than the title (filenames
beginning with the imprint string like `[Springer Finance]` or
`[Stochastic Modelling and Applied Probability]` tend to be the
clean text-based ones).

## Dependencies

`pdfinfo` and `pdftotext` from `poppler-utils`. The project venv does
not need any extra Python packages — the script uses only the stdlib.

```bash
# Arch:
sudo pacman -S poppler

# Debian / Ubuntu:
sudo apt install poppler-utils
```
