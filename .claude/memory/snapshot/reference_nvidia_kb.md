---
name: Reference — NVIDIA_Sims_Predict_NCU KB pattern
description: Sister repo at ~/NVIDIA_Sims_Predict_NCU/ is the model for the .claude knowledge-base layout (read-only, do not modify)
type: reference
originSessionId: de3df119-900b-4974-b428-e0bfc2d3eff7
---
`~/NVIDIA_Sims_Predict_NCU/` is the canonical reference for how this project's knowledge
base should be laid out. The repo is **read-only** — never edit it from a CFA_reading
session.

## Pattern to mirror

- `CLAUDE.md` at project root — purpose + critical rules + key paths.
- `.claude/knowledge/INDEX.md` — one-page inventory of subcorpora.
- `.claude/knowledge/<subcorpus>/<card>.md` — distilled cards with strict YAML
  frontmatter:
  - `Use when:` (when this card is relevant)
  - `Primary raw source:` (canonical PDF/page-range pointer)
  - `Supporting sources:` (other paths)
  - `Repo touchpoints:` (related cards or local files)
  - `Out of scope:` (what this card explicitly does NOT cover)
  - `Version family:` (which CFA cycle / book edition the card was distilled from)
- `.claude/skills/<task-skill>/SKILL.md` — task-shaped routers with `name:` and
  `description:` frontmatter.
- `scripts/kb/build_manifest.py` + `route_query.py` — Python that builds an FTS5
  SQLite manifest from the cards and routes UserPromptSubmit to the right card.
- `.claude/hooks/kb_reminder.sh` + `.claude/settings.json` — hook plumbing.
- `.humanize/bitlesson.md`, `.humanize/skill/`, `.humanize/rlcr/` — humanize plugin
  state.
- `plans/` — implementation plans produced by `/humanize:gen-plan`.
- `references/` — raw source materials (PDFs, manuals, papers).

## Where to look for examples

- Card example with rich frontmatter:
  `~/NVIDIA_Sims_Predict_NCU/.claude/knowledge/best-practices/perf-coalescing-memory.md`
- Skill example: `~/NVIDIA_Sims_Predict_NCU/.claude/skills/navigating-project-kb/SKILL.md`
- Settings hooks: `~/NVIDIA_Sims_Predict_NCU/.claude/settings.json`

When unsure how to format something for the CFA project, open the corresponding NVIDIA
file as the prototype and adapt the field names to finance terminology (drop GPU jargon,
keep the structural skeleton).
