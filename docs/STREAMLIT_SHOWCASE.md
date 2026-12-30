# Streamlit showcase implementation notes

## Purpose

This Streamlit application presents the GRC205 Business Continuity and Disaster Recovery assessment for the fictional **Northbridge Skills Institute** as a structured, practitioner-friendly case study. The six assessment task README files and the consolidated final report remain the authoritative source of truth.

## Page structure

- **Sidebar navigation:** switches between **Overview**, **Workstreams**, and **Evidence library**, provides one-click jump buttons to all six workstreams, and displays a persistent scope reminder that the exercise is fictional and modelled.
- **Overview:**
  - Compact top hero banner and explicit fictional/modelled scope notice.
  - Four-card scenario strip covering affected community (`1,800 learners · 90 staff`), initial site closure (`72 hours`), the `15-device` examination workstation shortfall (highlighted with amber risk styling), and the `NGN 3,000,000` annual strategy ceiling.
  - Operational constraints, critical assessment distinctions, and an expandable technical dependency diagram (derived from Task 1) paired with the baseline-versus-stress schedule boundary.
  - Interactive comparisons arranged in three tabs:
    1. **Disruption impact (Task 1):** toggle between 8-hour, 24-hour, and side-by-side views, filter functions F1–F5, inspect dynamic exposure summaries and a Vega-Lite horizontal bar chart, and expand worked calculations and model limits.
    2. **Recovery strategy & costs (Task 3):** stacked Vega-Lite cost chart comparing Cold (`NGN 1,200,000`), Warm (`NGN 2,100,000`), and Hot (`NGN 3,000,000`) packages (including mandatory `NGN 400,000` backups and `NGN 200,000` training/testing additions) against the `NGN 3,000,000` ceiling, interactive package trade-off cards, and an expandable explanation of why 24-hour exposure does not prove annual ROI.
    3. **Two-technician baseline (Task 5):** Vega-Lite timeline chart showing Technician 1 and Technician 2 assignments from `08:00` to `12:15 WAT` with the `11:00 WAT` examination deadline clearly marked.
  - **Six workstream cards** laid out in two aligned three-column rows (stacking sequentially `01` through `06` on narrow screens). Each card states the workstream purpose, key decision or evidence, primary risk flag, and an action button that opens the workstream directly.
- **Workstreams:**
  - Workstream selector, direct GitHub source-folder link, structured summary panel, and previous/next navigation.
  - Tailored, source-derived interactive visual aids for each task (Task 1 impact explorer, Task 2 checkpoint-age vs. RPO comparator, Task 3 strategy cost comparator, Task 4 role-filterable 11-row RACI matrix, Task 5 baseline Gantt / four-inject tabletop inspector, and Task 6 KPI evidence dashboard).
  - Full repository `README.md` content rendered cleanly with relative links rewritten to repository GitHub URLs, inline Task 1 equations normalised for 16 px readability, and embedded Mermaid definitions replaced in-place by accessible structured diagrams/charts (with original Mermaid code available in collapsed expanders).
- **Evidence library:**
  - Direct links to the consolidated PDF and Word final reports, GitHub repository, and root `README.md`.
  - Six-workstream evidence index mapping each task to its weighting, evidence classification, and GitHub source directory.
  - Explicit scope, interpretation, and academic-integrity boundaries.

## Visual and typography choices

- **Uniform 12 pt (16 px) text and 1.5 line spacing:** enforced across all visible text—headings, body copy, metric cards, labels, buttons, captions, tables, sidebar items, and Vega-Lite chart axes/legends/titles—via `.streamlit/config.toml` and targeted CSS/Vega-Lite configuration.
- **Hierarchy without enlarging font size:** visual structure relies on font weight (`400`–`800`), letter spacing, uppercase section eyebrows, crisp `1 px` card borders, top/left accent rules, and consistent spacing rather than enlarged headings.
- **Justification and alignment:** paragraphs wrapping beyond two lines are fully justified (`text-align: justify`), while headings, labels, metric values, captions, links, buttons, table cells, and navigation remain left-aligned.
- **Restrained, coordinated palette:** deep navy (`#102a43`) for primary text, deep teal (`#0f6b63`) for primary actions and structural accents, pale neutral surfaces (`#f5f7fa` canvas, `#ffffff` cards), and amber (`#c96a00` / `#fff8eb`) or red (`#c53030` / `#fef2f2`) reserved strictly for risks, shortfalls, and objective breaches.
- **Accessibility and responsiveness:** visible `2 px` focus outlines for keyboard users, `prefers-reduced-motion` support, responsive CSS grids and scrollable table wrappers to prevent horizontal overflow on mobile widths, and reduced top padding so the hero sits higher in the viewport.

## Evidence sources

All quantitative values, role definitions, schedule timings, tabletop injects, corrective actions, and KPIs come directly from the repository source files:

- `README.md` — scenario parameters, analytical summary, and submission scope.
- `01-business-impact-analysis/README.md` — five-function BIA, 8 h / 24 h impact calculations (`NGN 1,200,000` / `NGN 3,360,000`), priorities, dependency risks, and dependency map.
- `02-recovery-objectives-backups/README.md` — proposed RTO/RPO/MTD targets, B01–B04 and disconnected fallback checkpoint ages, RPO gaps, and 3-2-1 protected backup design.
- `03-strategy-and-budget/README.md` — Cold (`NGN 1.2m`), Warm (`NGN 2.1m`), and Hot (`NGN 3.0m`) package budgets, headroom, provisional warm-site recommendation, residual risks, and ROI caveats.
- `04-continuity-recovery-plan/README.md` — governance roles, 11-row single-accountability RACI, 72-hour temporary services, 8-step DR runbook, 176-word proposed learner notice, and six site-return gates.
- `05-recovery-schedule-exercise/README.md` — modelled two-technician Day 0 baseline (`11:45` LMS01; `12:15` all five), four simulated 45-minute tabletop injects (including minute-30 DB01 integrity failure), and eight proposed corrective actions (`CA01`–`CA08`, `0` closed).
- `06-governance-and-kpis/README.md` — ownership, version control, 12-month testing calendar, educational NIST SP 800-34 / ISO 22301 mapping, six KPIs (`K1`–`K6`), and Level 2 to Level 3 improvement milestones.
- `final-submission/GRC205_BCDR_Assignment_2025-GCR-12684.pdf` and `.docx` — consolidated academic report linked from the Evidence library.

No separate BCDR image assets exist in this repository. All charts and diagrams are rendered natively from documented numbers and structure using Streamlit's built-in Vega-Lite support (no additional Python dependencies beyond `requirements.txt`).

## Local setup and run steps

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

On Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

## Public scope and privacy

This application presents a fictional academic simulation. Financial impacts, checkpoint ages, recovery timings, and tabletop decisions are modelled or simulated exercise outputs and do not prove an implemented or tested organisational continuity programme. Personal academic identifiers (such as student registration numbers and institutional email addresses) are omitted from the app UI while preserving repository links to the existing final report files.
