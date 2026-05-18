# Codex Working Instructions

## Default Research And Report Workflow

For substantive user questions in this workspace, especially questions asking for
explanation, investment/finance analysis, market examples, academic support,
historical evidence, or a professional report, use the following workflow unless
the user explicitly requests a shorter answer or a different format.

1. Initialize or reuse a local `uv` Python environment.
   - Prefer an isolated project directory for the analysis.
   - Keep generated artifacts organized under directories such as `outputs/`,
     `outputs/data/`, and `outputs/figures/`.
   - Include reproducibility commands such as `uv sync` and `uv run ...`.

2. Conduct web search and deep research.
   - Use credible, primary, academic, regulatory, company, exchange, or
     professional sources where available.
   - Cite sources in the final report.
   - For current market, legal, product, or institutional facts, verify with
     up-to-date sources rather than relying on memory.

3. Fetch real historical data and build a vivid demonstration.
   - Use real market, financial, economic, or other historical data whenever
     feasible.
   - Save raw and computed data locally.
   - Build charts, scenario tables, and calculations that make the mechanism
     concrete.
   - If real data cannot be fetched, explain the blocker and provide the best
     reproducible fallback.

4. Compile a complete Markdown report.
   - Include an executive summary, assumptions, methodology, formulas, real-data
     results, figures, interpretation, limitations, sources, and reproducibility
     instructions.
   - Use professional math notation where it clarifies the answer.
   - Embed or link generated figures and tables.
   - Save the report as a Markdown file in the project outputs directory.

This workflow is a default for serious analytical questions. It does not need to
be applied to trivial commands, small code edits, narrow debugging tasks, or cases
where the user explicitly asks for a concise response.

