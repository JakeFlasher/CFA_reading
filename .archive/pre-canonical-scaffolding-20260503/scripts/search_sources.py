#!/usr/bin/env python3
"""Search local source PDFs/EPUBs by source_id and report page snippets."""

from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Source:
    source_id: str
    title: str
    path: Path
    type: str


def parse_sources(root: Path) -> dict[str, Source]:
    catalog = root / "references" / "sources.yaml"
    records: list[dict[str, str]] = []
    current: dict[str, str] | None = None

    for raw in catalog.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if line.startswith("  - source_id:"):
            if current:
                records.append(current)
            current = {"source_id": line.split(":", 1)[1].strip()}
            continue
        if current is None or not line.startswith("    ") or ":" not in line:
            continue
        key, value = line.strip().split(":", 1)
        current[key] = value.strip()

    if current:
        records.append(current)

    out: dict[str, Source] = {}
    for record in records:
        source_id = record.get("source_id", "")
        path = record.get("path", "")
        if not source_id or not path:
            continue
        out[source_id] = Source(
            source_id=source_id,
            title=record.get("title", source_id),
            path=root / path,
            type=record.get("type", Path(path).suffix.lstrip(".")).lower(),
        )
    return out


def cache_key(source: Source) -> dict[str, object]:
    stat = source.path.stat()
    return {"path": str(source.path), "mtime_ns": stat.st_mtime_ns, "size": stat.st_size}


def cache_paths(root: Path, source: Source) -> tuple[Path, Path]:
    cache_dir = root / ".cache" / "kb_text"
    cache_dir.mkdir(parents=True, exist_ok=True)
    return cache_dir / f"{source.source_id}.txt", cache_dir / f"{source.source_id}.json"


def cached_text(root: Path, source: Source) -> str | None:
    text_path, meta_path = cache_paths(root, source)
    if not text_path.exists() or not meta_path.exists():
        return None
    try:
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return None
    if meta != cache_key(source):
        return None
    return text_path.read_text(encoding="utf-8", errors="replace")


def write_cache(root: Path, source: Source, text: str) -> None:
    text_path, meta_path = cache_paths(root, source)
    text_path.write_text(text, encoding="utf-8")
    meta_path.write_text(json.dumps(cache_key(source), indent=2) + "\n", encoding="utf-8")


def pdf_text(source: Source) -> str:
    proc = subprocess.run(
        ["pdftotext", "-layout", "-enc", "UTF-8", str(source.path), "-"],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.decode("utf-8", errors="replace").strip())
    return proc.stdout.decode("utf-8", errors="replace")


TAG_RE = re.compile(r"<[^>]+>")


def epub_text(source: Source) -> str:
    chunks: list[str] = []
    with zipfile.ZipFile(source.path) as zf:
        for name in sorted(zf.namelist()):
            if not name.lower().endswith((".html", ".xhtml", ".htm")):
                continue
            raw = zf.read(name).decode("utf-8", errors="replace")
            text = TAG_RE.sub(" ", raw)
            text = html.unescape(text)
            chunks.append(f"\n=== {name} ===\n{text}")
    return "\f".join(chunks)


def get_text(root: Path, source: Source, use_cache: bool) -> str:
    if use_cache:
        text = cached_text(root, source)
        if text is not None:
            return text

    if source.type == "pdf":
        text = pdf_text(source)
    elif source.type == "epub":
        text = epub_text(source)
    else:
        text = source.path.read_text(encoding="utf-8", errors="replace")

    if use_cache:
        write_cache(root, source, text)
    return text


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def snippet(page_text: str, match: re.Match[str], context: int) -> str:
    start = max(0, match.start() - context)
    end = min(len(page_text), match.end() + context)
    return normalize(page_text[start:end])


def search_source(
    root: Path,
    source: Source,
    patterns: list[re.Pattern[str]],
    max_results: int,
    context: int,
    use_cache: bool,
    page_min: int | None,
    page_max: int | None,
) -> list[dict[str, object]]:
    text = get_text(root, source, use_cache)
    pages = text.split("\f")
    results: list[dict[str, object]] = []

    for page_num, page in enumerate(pages, start=1):
        if source.type == "pdf":
            if page_min is not None and page_num < page_min:
                continue
            if page_max is not None and page_num > page_max:
                continue
        for pattern in patterns:
            for match in pattern.finditer(page):
                results.append(
                    {
                        "source_id": source.source_id,
                        "title": source.title,
                        "path": str(source.path.relative_to(root)),
                        "page": page_num if source.type == "pdf" else None,
                        "query": pattern.pattern,
                        "snippet": snippet(page, match, context),
                    }
                )
                if len(results) >= max_results:
                    return results
    return results


def print_markdown(results: list[dict[str, object]]) -> None:
    for result in results:
        loc = f"p. {result['page']}" if result["page"] else "epub location"
        print(f"- `{result['source_id']}` {loc} -- {result['snippet']}")


def print_jsonl(results: list[dict[str, object]]) -> None:
    for result in results:
        print(json.dumps(result, ensure_ascii=False))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--source-id", action="append", default=[])
    parser.add_argument("--all", action="store_true", help="Search all catalogued local sources")
    parser.add_argument("--query", action="append", required=True, help="Case-insensitive regex query")
    parser.add_argument("--max-results", type=int, default=8)
    parser.add_argument("--context", type=int, default=220)
    parser.add_argument("--page-min", type=int, default=None)
    parser.add_argument("--page-max", type=int, default=None)
    parser.add_argument("--no-cache", action="store_true")
    parser.add_argument("--format", choices=["markdown", "jsonl"], default="markdown")
    args = parser.parse_args()

    if args.max_results < 1:
        parser.error("--max-results must be >= 1")
    if args.context < 0:
        parser.error("--context must be >= 0")
    if args.page_min is not None and args.page_min < 1:
        parser.error("--page-min must be >= 1")
    if args.page_max is not None and args.page_max < 1:
        parser.error("--page-max must be >= 1")
    if args.page_min is not None and args.page_max is not None and args.page_min > args.page_max:
        parser.error("--page-min cannot be greater than --page-max")

    root = Path(args.root).resolve()
    sources = parse_sources(root)
    if args.all:
        selected = list(sources.values())
    else:
        missing = [sid for sid in args.source_id if sid not in sources]
        if missing:
            print(f"unknown source_id: {', '.join(missing)}", file=sys.stderr)
            return 2
        selected = [sources[sid] for sid in args.source_id]

    if not selected:
        print("select at least one --source-id or pass --all", file=sys.stderr)
        return 2

    try:
        patterns = [re.compile(q, re.IGNORECASE) for q in args.query]
    except re.error as exc:
        print(f"invalid --query regex: {exc}", file=sys.stderr)
        return 2
    all_results: list[dict[str, object]] = []
    for source in selected:
        if not source.path.exists():
            print(f"missing path for {source.source_id}: {source.path}", file=sys.stderr)
            continue
        all_results.extend(
            search_source(
                root=root,
                source=source,
                patterns=patterns,
                max_results=args.max_results,
                context=args.context,
                use_cache=not args.no_cache,
                page_min=args.page_min,
                page_max=args.page_max,
            )
        )
        if len(all_results) >= args.max_results:
            all_results = all_results[: args.max_results]
            break

    if args.format == "jsonl":
        print_jsonl(all_results)
    else:
        print_markdown(all_results)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
