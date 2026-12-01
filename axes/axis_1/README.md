# Axis 1 — AI adoption and profiles

Owner: Paul. Branch: `axis-1`. Proposed reviewer: Simon.

Question: how does reported AI use vary by professional experience and role?

## Files and data flow

| File | Responsibility |
|---|---|
| `exploration.ipynb` | Executed investigation: scope, coverage, observations, hypothesis, comparison and limitations |
| `analysis.py` | `with_career_groups` creates 0–5 and 6+ groups; `adoption_table` returns counts, rates, coverage and missing-answer scenarios; `subgroup_comparison` repeats the experience comparison within subgroups |
| `view.py` | `render(population)` adds this axis's controls and displays the results |
| `../../pages/1_Adoption.py` | Streamlit entry point, calling the common population helper and then this view |
| `__init__.py` | Makes the axis importable as a Python package |

The page uses the shared flow: CSV loading → prepared France population → cached common population → common filters → employment filter → pure analysis functions → chart and table. Calculations do not import Streamlit. The notebook and interface reuse the same calculation functions.

## Run and inspect

Follow the root README to download the data and install the locked dependencies. In the project directory:

```bash
uv run streamlit run app.py
```

Open **Adoption** in the sidebar. To rerun the notebook:

```bash
uv sync --locked --group exploration
uv run --group exploration jupyter lab
```

Open `axes/axis_1/exploration.ipynb` and run all cells. The root is located from the current directory, so it also runs when Jupyter starts inside the axis folder. The notebook requires `analysis.py`, `__init__.py` and the common `src/` modules.

## Filters, cache and session data

The common role and experience filters apply before this axis's employment filter. Empty selections include all eligible values, including unanswered values. The experience selector switches between two and five groups. A separate role chart is always displayed, followed by a subgroup comparison table and missing-answer scenarios.

`axis_1_employment` and `axis_1_experience_view` store widget choices in the browser session. The axis reuses the common data cache and adds no new cache; the small summaries are recomputed when filters change. Raw responses are not stored in session state.

## Population and denominators

The original eligible population is 628 respondents: 2026, France, coding as a primary part of the job, across industries. AI use includes several AI categories, not just coding assistants. Explicit non-use is False; unanswered, unrecognised and contradictory answers remain unknown.

Each group's rate is `users_n / answered_n × 100`. `selected_n` also includes unknown AI use. Unknown experience or role values are excluded only from comparisons using that grouping. There are 507 usable AI-use answers overall, but 488 among the 607 respondents with known experience.

Each chart embeds the year, scope, filters, selected count and denominators. Groups with fewer than 20 usable answers are hidden from the chart but kept in the table. This is a display rule, not a guarantee of precision. Missing-answer scenarios use all selected people in each known group; they are not confidence intervals.

## Findings and limits

Unfiltered: 278/353 (78.8%) for 6+ years versus 93/135 (68.9%) for 0–5 years, a 9.9 percentage-point difference. The difference is 5.2 points within full-stack developers and 7.6 among employed respondents. These are separate subgroup checks, not a full adjustment. Extreme missing-answer scenarios overlap, so non-response could change the ordering.

The pilot could include both early-career and experienced participants and check onboarding needs locally. This volunteer survey does not establish causal effects, productivity gains or percentages for DINUM staff. The hypothesis and threshold followed exploration of the same data. No 2025 comparison is used. The original notebook findings stay explicitly labelled when current page filters change.

## Review and integration

The notebook was rerun from its own folder with all seven code cells completing. Before merging, the reviewer should check the default chart against the notebook, employment filtering, both experience grouping choices, the separate role chart and the subgroup comparison table, and the warning when no group has 20 usable answers. Clear filters to restore 628 selected respondents. The combined five-axis app still needs group review and integration before any deployment.

Keep the notebook, calculation module and package file together in the analysis commit. The interface commit needs both `view.py` and `pages/1_Adoption.py`, and depends on that analysis commit. This documentation can follow separately.
