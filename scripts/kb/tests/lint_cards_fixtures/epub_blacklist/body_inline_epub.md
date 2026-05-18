---
Use when: fixture demonstrating EPUB-in-body rejection
Primary raw source: Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf pp.10-12
Supporting sources: -
Repo touchpoints: -
Out of scope: -
Version family: fixture-only
CFA Relevance: extension
Source Stance: primary-calamos
---

# EPUB-blacklist fixture — body inline

## Intuition

```
[box]
```

## Definition

This card body inline-cites an EPUB: see Maitland (2022) at
Maitland_Nelson_Partlow_2022_Convertible_Securities.epub ch.4. The linter must
reject this even though the frontmatter is clean.

## Mathematical Reasoning

EPUBs are non-quotable per DEC-2 in any context.

## See Also

- N/A

## Escalate to Raw When

EPUB-blacklist body fixture.
