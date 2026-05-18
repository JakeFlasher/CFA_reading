# Proposed Directory Structure (Topic-First Reorganization)

This document captures the topic-first directory reorganization that v0.1 of the hypergraph must survive. AC-13 of `plans/first_demo_plan.md` requires that `cfa_kg lint`, `cfa_kg replay-check`, and `cfa_kg export-hif` all stay exit-clean across the simulated rename below.

## Current vs Target

| Current Path | Target Path | Status |
|--------------|-------------|--------|
| `CFA_Program_Curriculum/` | `00_CFA_Curriculum/` | Pending rename |
| `Convertible_Bonds/classic_books_CB_english/` | `08_Convertible_Bonds/` | Pending rename |
| `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` | `07_Derivatives_and_Volatility/Hull_2021_Options_Futures_and_Other_Derivatives.pdf` | Pending move + rename |
| `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` | `06_Fixed_Income_and_Credit/Lando_2004_Credit_Risk_Modeling.pdf` | Pending move + rename |
| `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` | `01_Quantitative_Methods/Glasserman_2003_Monte_Carlo_Methods.pdf` | Pending move + rename |
| `Convertible_Bonds/classic_pricing_books_english/Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf` | `08_Convertible_Bonds/Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf` | Pending move only |
| `02_Economics/`, `09_Portfolio_Management_and_Asset_Pricing/`, `11_Risk_Management/` | (already renamed) | Done |

## Path-Independence Invariant

Every card and every edge in `vault/cards/` and `vault/edges/` references sources by `source_id` only. Filesystem paths appear in exactly one place: `vault/sources.yaml`. After a rename, only `vault/sources.yaml` needs editing; no card or edge file changes.

## z-Library Renaming Robustness

A second invariant covers DEC-6: many existing wave-1 books arrive with z-library default filenames (e.g. `Title (Author) (z-library.sk, ...).pdf`). The fixture under `tests/fixtures/zlib_renamed/sources.yaml` proves that the same vault works after such a rename, again by editing only `sources.yaml`.
