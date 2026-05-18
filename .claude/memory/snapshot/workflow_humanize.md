---
name: Workflow — humanize plugin (gen-idea → gen-plan → start-rlcr-loop)
description: Project uses the humanize plugin's RLCR loop with Codex review for major work
type: project
originSessionId: de3df119-900b-4974-b428-e0bfc2d3eff7
---
The user runs the humanize plugin commands in this order for non-trivial work:

1. `/humanize:gen-idea <loose-idea-text>` — Claude lead + N parallel Explore subagents
   produce a directed-diversity idea draft to `.humanize/ideas/<slug>-<timestamp>.md`.
   Read-only, no source modifications.
2. `/humanize:gen-plan --input <draft.md> --output <plan.md>` — Codex first-pass
   analysis → Claude candidate plan → Codex iterative convergence → final structured
   plan with AC-X format, path boundaries, task breakdown.
3. `/humanize:start-rlcr-loop <plan.md>` — RLCR (round-levelled coding review) loop
   that ping-pongs between Claude (coding) and Codex (analysis), one round at a time.

**Why:** The user trusts Codex as an independent reviewer and wants its critique on
every plan and on each round of implementation. Solo Claude work is reserved for tiny
edits.

**How to apply:** When the user asks to "plan something" or "build a feature", suggest
the gen-idea → gen-plan flow rather than diving into code. When invoking gen-idea,
pass the user's idea text verbatim (do NOT paraphrase). When invoking gen-plan, ensure
an idea draft already exists.

**Hard constraint inherited from gen-idea/gen-plan**: those commands are draft-only and
plan-only. They MUST NOT implement features or modify source code. Implementation
happens later inside the RLCR loop.

**BitLesson discipline**: lessons learned in RLCR rounds are recorded in
`.humanize/bitlesson.md` using the strict template shown in the NVIDIA reference repo.
