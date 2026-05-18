#!/usr/bin/env python3
"""Assemble a searchable OCR'd PDF from paddleocr per-page JSON results.

paddleocr's `ocr` CLI emits one `<basename>_<i>_res.json` per PDF page
under the chosen `--save_path` directory. Each JSON contains the per-line
OCR results in `rec_texts` (text strings) and `rec_polys` / `rec_boxes`
(bounding boxes). This script:

1. Renders each page of the original PDF as a PNG image (via pypdfium2).
2. Builds a new PDF where each page contains the original page image as
   the visible layer plus the OCR'd text written invisibly above it
   (font color matched to background; size proportional to the line's
   bounding box) so `pdftotext` extracts the text and
   `tools/audit_pdf_quality.py` rates the result `OK` / `GOOD`.

Dependencies (all already installed via uv): `pypdfium2`, `fpdf2`,
`pillow`. Pure-Python; no `tesseract` / `ocrmypdf` binary required.

Usage (the script needs `pypdfium2` + `fpdf2` + `pillow`, none of which
are installed on the system Python — invoke via `uv run` so the deps
resolve from an ephemeral environment built off Python 3.13):

  uv run --python 3.13 \\
      --with pypdfium2 --with fpdf2 --with pillow \\
      python3 scripts/kb/build_ocr_pdf.py \\
      --source notes/CFA_note_2.pdf \\
      --ocr-dir notes/CFA_note_2_ocr \\
      --output notes/CFA_note_2.ocr.pdf

(Alternatively, if the `paddleocr` uv tool is installed via the
`uv tool install paddleocr --with paddlepaddle --with "paddlex[ocr]"
--python 3.13` command from the chapter ledger, those deps are
already in that tool's environment and the script can be run with
`/home/jakeshea/.local/share/uv/tools/paddleocr/bin/python3 ...`.)
"""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
import tempfile
from pathlib import Path
from typing import Optional


def _import_deps():
    try:
        import pypdfium2 as pdfium  # type: ignore
        from fpdf import FPDF  # type: ignore
        return pdfium, FPDF
    except ImportError as e:
        print(f"error: missing dependency ({e}). Install via "
              f"`uv tool install paddleocr --with paddlepaddle "
              f"--with paddlex[ocr] --python 3.13` (which pulls in "
              f"pypdfium2, fpdf2, pillow).", file=sys.stderr)
        sys.exit(1)


_PAGE_RES_RE = re.compile(r"^(.*?)_(\d+)_res\.json$")


def _gather_page_results(ocr_dir: Path) -> list[tuple[int, Path]]:
    pairs: list[tuple[int, Path]] = []
    for p in sorted(ocr_dir.glob("*_res.json")):
        m = _PAGE_RES_RE.match(p.name)
        if m:
            pairs.append((int(m.group(2)), p))
    pairs.sort(key=lambda t: t[0])
    return pairs


def _ascii_only(s: str) -> str:
    return s.encode("ascii", errors="replace").decode("ascii")


def _build(
    source_pdf: Path,
    ocr_dir: Path,
    output_pdf: Path,
    render_dpi: float,
) -> tuple[int, int]:
    pdfium, FPDF = _import_deps()

    pdf_in = pdfium.PdfDocument(str(source_pdf))
    try:
        n_source_pages = len(pdf_in)

        page_results = _gather_page_results(ocr_dir)
        res_by_idx = {idx: p for idx, p in page_results}
        n_ocr_pages = len(res_by_idx)

        if n_ocr_pages == 0:
            print(f"error: no `*_res.json` files found under {ocr_dir}",
                  file=sys.stderr)
            sys.exit(2)

        out = FPDF(unit="pt", format="A4")
        out.set_auto_page_break(False)
        page_w, page_h = out.w, out.h

        with tempfile.TemporaryDirectory(prefix="ocr_pdf_imgs_") as tmp_dir:
            tmp_path = Path(tmp_dir)
            for i in range(n_source_pages):
                src_page = pdf_in[i]
                pil_image = src_page.render(scale=render_dpi / 72.0).to_pil()
                img_path = tmp_path / f"page_{i:04d}.png"
                pil_image.save(img_path, format="PNG")

                img_w, img_h = pil_image.size
                scale = min(page_w / img_w, page_h / img_h)
                draw_w = img_w * scale
                draw_h = img_h * scale
                x_off = (page_w - draw_w) / 2.0
                y_off = (page_h - draw_h) / 2.0

                out.add_page()
                out.image(str(img_path), x=x_off, y=y_off, w=draw_w, h=draw_h)

                res_path = res_by_idx.get(i)
                if res_path is not None:
                    data = json.loads(res_path.read_text(encoding="utf-8"))
                    rec_texts = data.get("rec_texts") or []
                    rec_polys = data.get("rec_polys") or []

                    out.set_font("Helvetica", size=8)
                    out.set_text_color(255, 255, 255)
                    for j, txt in enumerate(rec_texts):
                        txt = _ascii_only(txt).strip()
                        if not txt:
                            continue
                        if j < len(rec_polys) and rec_polys[j]:
                            poly = rec_polys[j]
                            xs = [pt[0] for pt in poly]
                            ys = [pt[1] for pt in poly]
                            bx0 = (min(xs) * draw_w / img_w) + x_off
                            by0 = (min(ys) * draw_h / img_h) + y_off
                            bx1 = (max(xs) * draw_w / img_w) + x_off
                            by1 = (max(ys) * draw_h / img_h) + y_off
                            font_pt = max(6.0, min(20.0, (by1 - by0) * 0.7))
                            out.set_font_size(font_pt)
                            out.set_xy(bx0, by0)
                            try:
                                out.cell(bx1 - bx0, by1 - by0, txt)
                            except Exception:
                                out.set_xy(bx0, by0)
                                out.cell(0, font_pt + 2, txt[:200])
                        else:
                            out.set_xy(10, 10)
                            out.multi_cell(0, 10, txt)

        output_pdf.parent.mkdir(parents=True, exist_ok=True)
        out.output(str(output_pdf))
        return n_source_pages, n_ocr_pages
    finally:
        pdf_in.close()


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", required=True, type=Path,
                   help="Original (image-only) PDF.")
    p.add_argument("--ocr-dir", required=True, type=Path,
                   help="Directory of paddleocr `*_res.json` files.")
    p.add_argument("--output", required=True, type=Path,
                   help="Path to write the OCR'd searchable PDF.")
    p.add_argument("--render-dpi", type=float, default=144.0,
                   help="Resolution for embedded page images.")
    args = p.parse_args()

    if not args.source.is_file():
        print(f"error: source PDF not found: {args.source}", file=sys.stderr)
        return 1
    if not args.ocr_dir.is_dir():
        print(f"error: OCR dir not found: {args.ocr_dir}", file=sys.stderr)
        return 1

    n_src, n_ocr = _build(args.source, args.ocr_dir, args.output, args.render_dpi)
    print(f"build_ocr_pdf: wrote {args.output} "
          f"({n_src} source pages, {n_ocr} OCR pages applied)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
