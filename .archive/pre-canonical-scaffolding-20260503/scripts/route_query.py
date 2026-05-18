#!/usr/bin/env python3
"""Route finance prompts to likely knowledge cards."""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
from pathlib import Path


SKILL_BY_SUBCORPUS = {
    "quantitative-methods": "applying-quantitative-methods",
    "cfa-curriculum": "studying-cfa-curriculum",
    "corporate-issuers": "analyzing-corporate-issuers",
    "economics": "analyzing-financial-statements-and-equity",
    "financial-reporting-analysis": "analyzing-financial-statements-and-equity",
    "equity": "analyzing-financial-statements-and-equity",
    "fixed-income-credit": "modeling-fixed-income-credit-and-derivatives",
    "derivatives": "modeling-fixed-income-credit-and-derivatives",
    "portfolio-management": "designing-portfolios-and-risk-models",
    "risk-management": "designing-portfolios-and-risk-models",
    "behavioral-finance": "designing-portfolios-and-risk-models",
    "alternative-investments": "designing-portfolios-and-risk-models",
    "convertible-bonds": "researching-convertible-bonds",
    "cross-domain": "navigating-finance-kb",
}

BOOSTS = {
    "cfa-curriculum": [
        "cfa",
        "level i",
        "level ii",
        "level iii",
        "topic weight",
        "ethics",
        "gips",
        "exam",
    ],
    "quantitative-methods": [
        "time value",
        "probability",
        "bayes",
        "conditional expectation",
        "sampling",
        "inference",
        "hypothesis",
        "bootstrap",
        "monte carlo",
        "simulation",
        "backtest",
    ],
    "corporate-issuers": [
        "corporate issuer",
        "capital allocation",
        "working capital",
        "npv",
        "irr",
        "roic",
        "capital structure",
        "modigliani",
        "governance",
        "esg",
        "restructuring",
        "dividend",
        "buyback",
    ],
    "financial-reporting-analysis": [
        "financial statement",
        "accounting",
        "ifrs",
        "gaap",
        "residual income",
        "revenue recognition",
        "earnings",
        "accrual",
    ],
    "equity": ["equity valuation", "dcf", "wacc", "fcff", "fcfe", "terminal value", "multiples"],
    "economics": ["economics", "inflation", "macro", "micro", "currency", "growth"],
    "fixed-income-credit": [
        "duration",
        "convexity",
        "yield",
        "credit spread",
        "default",
        "cds",
        "cva",
        "xva",
        "counterparty",
    ],
    "derivatives": ["option", "futures", "swap", "greeks", "black scholes", "monte carlo", "hedging"],
    "portfolio-management": [
        "portfolio",
        "asset pricing",
        "capm",
        "factor",
        "manager",
        "allocation",
        "ips",
        "investment policy",
        "suitability",
        "performance",
        "attribution",
        "backtesting",
        "active management",
        "rebalancing",
    ],
    "risk-management": ["var", "expected shortfall", "stress", "basel", "tail", "backtesting"],
    "behavioral-finance": ["behavioral", "bias", "sentiment", "limits to arbitrage", "crisis"],
    "alternative-investments": [
        "alternative",
        "private equity",
        "private credit",
        "private markets",
        "private fund",
        "hedge fund",
        "real assets",
        "infrastructure",
        "commodities",
        "commitment",
        "lockup",
    ],
    "convertible-bonds": ["convertible", "conversion", "parity", "bond floor", "call protection", "reset"],
    "cross-domain": ["which card", "where", "knowledge base", "kb", "route"],
}

STOPWORDS = {
    "and",
    "cards",
    "current",
    "explain",
    "finance",
    "financial",
    "how",
    "local",
    "market",
    "risk",
    "should",
    "the",
    "use",
    "versus",
    "what",
    "which",
    "with",
}

FINANCE_RE = re.compile(
    r"\b(CFA|ethics|GIPS|valuation|DCF|WACC|equity|accounting|IFRS|GAAP|"
    r"quant|probability|hypothesis|inference|bootstrap|simulation|backtest|"
    r"governance|ESG|bond|duration|convexity|CDS|CVA|XVA|option|futures|swap|"
    r"derivative|VaR|portfolio|CAPM|factor|IPS)\b|"
    r"\bfinancial statement\b|\bresidual income\b|\bterminal value\b|"
    r"\blocal citation\b|\bpage evidence\b|\bsource evidence\b|\bcitation\b|"
    r"\bMonte Carlo\b|\bcorporate issuer\b|\bcapital allocation\b|\bworking capital\b|"
    r"\bcapital structure\b|\byield curve\b|\bcredit spread\b|"
    r"\bexpected shortfall\b|\bstress test\b|\basset pricing\b|"
    r"\binvestment policy\b|\bperformance attribution\b|\bmanager selection\b|"
    r"\balternative investment\b|\bprivate equity\b|\bprivate credit\b|"
    r"\bprivate markets\b|\bprivate fund\b|\bhedge fund\b|\bbehavioral finance\b|"
    r"\bconvertible bond\b|\bconvertible arbitrage\b",
    re.IGNORECASE,
)

EVIDENCE_RE = re.compile(
    r"\b(local\s+)?(citation|citations|page evidence|source evidence|page anchor|page anchors|local evidence)\b|"
    r"\bsource_id\b",
    re.IGNORECASE,
)


def read_prompt() -> str:
    raw = sys.stdin.read()
    if not raw.strip():
        return ""
    try:
        event = json.loads(raw)
    except json.JSONDecodeError:
        return raw.strip()
    return str(event.get("prompt") or event.get("message") or "")


def query(root: Path, prompt: str, top: int) -> list[tuple[str, str, str, str]]:
    db = root / ".claude" / "kb_manifest.sqlite"
    if not db.exists():
        return []
    conn = sqlite3.connect(db)
    try:
        rows = conn.execute("SELECT path, title, subcorpus, use_when, headings FROM cards").fetchall()
    except sqlite3.Error:
        rows = []
    finally:
        conn.close()

    prompt_l = prompt.lower()
    terms = {t for t in re.findall(r"[a-z0-9_]+", prompt_l) if len(t) > 2 and t not in STOPWORDS}
    scored: list[tuple[int, tuple[str, str, str, str]]] = []
    for path, title, subcorpus, use_when, headings in rows:
        haystack = " ".join([str(path), str(title), str(subcorpus), str(use_when), str(headings)]).lower()
        haystack_terms = set(re.findall(r"[a-z0-9_]+", haystack))
        score = sum(1 for term in terms if term in haystack_terms)
        for phrase in BOOSTS.get(str(subcorpus), []):
            if phrase in prompt_l:
                score += 6
        if str(path).endswith("INDEX.md") and "index" not in prompt_l and "inventory" not in prompt_l:
            score -= 2
        if score >= 2:
            scored.append((score, (str(path), str(title), str(subcorpus), str(use_when))))

    scored.sort(key=lambda item: item[0], reverse=True)
    return [row for _, row in scored[:top]]


def fallback(root: Path, prompt: str, top: int) -> list[tuple[str, str, str, str]]:
    manifest = root / ".claude" / "kb_manifest.json"
    if not manifest.exists():
        return []
    try:
        records = json.loads(manifest.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []
    terms = {t for t in re.findall(r"[a-z0-9_]+", prompt.lower()) if len(t) > 2 and t not in STOPWORDS}
    scored = []
    for record in records:
        text = " ".join(
            [
                record.get("path", ""),
                record.get("title", ""),
                str(record.get("frontmatter", {}).get("use_when", "")),
                " ".join(record.get("headings", [])),
            ]
        ).lower()
        text_terms = set(re.findall(r"[a-z0-9_]+", text))
        score = sum(1 for term in terms if term in text_terms)
        if score >= 2:
            scored.append((score, record))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [
        (
            r["path"],
            r.get("title", ""),
            r.get("subcorpus", ""),
            str(r.get("frontmatter", {}).get("use_when", "")),
        )
        for _, r in scored[:top]
    ]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--top", type=int, default=3)
    args = parser.parse_args()

    root = Path(args.root).resolve()
    prompt = read_prompt()
    if not prompt or not FINANCE_RE.search(prompt):
        return 0

    rows = query(root, prompt, args.top) or fallback(root, prompt, args.top)
    if not rows:
        print("[KB] Finance-relevant prompt. Start at `.claude/knowledge/INDEX.md`.")
        if EVIDENCE_RE.search(prompt):
            print("  - `references/local_citation_index.md` (first-pass page anchors)")
            print("  - `references/sources.yaml` (source_id to local path mapping)")
        return 0

    skill = SKILL_BY_SUBCORPUS.get(rows[0][2], "navigating-finance-kb")
    print("[KB] Finance-relevant prompt. Open + cite under `## Knowledge Consulted`:")
    print(f"  - skill: `.claude/skills/{skill}/SKILL.md`")
    if EVIDENCE_RE.search(prompt):
        print("  - `references/local_citation_index.md` (first-pass page anchors)")
        print("  - `references/sources.yaml` (source_id to local path mapping)")
    for path, title, _, use_when in rows:
        suffix = f" -- {use_when}" if use_when else ""
        print(f"  - `{path}` ({title}){suffix}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
