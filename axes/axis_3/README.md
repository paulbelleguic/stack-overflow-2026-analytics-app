# Axis 3 — Which tasks do developers already do with AI?

Question: for which tasks do French developers already use AI, for which do they expect to use it more, and for which do they not plan to use it? The answer helps the DINUM pilot choose its first tasks.

## Files

| File | Role |
|---|---|
| `exploration.ipynb` | Exploration: question, observations, hypothesis, test, sub-groups, alternative explanation, conclusion |
| `analysis.py` | Calculations with pandas only, no Streamlit |
| `view.py` | `render(population)`: filters, charts and captions |
| `../../pages/3_Tasks.py` | Page entry: common population, then `render` |

## Data and decisions

- Fields: `AIWorkCurrentlyUse`, `AIWorkExpectMore`, `AIWorkExpectLess`, `AIWorkDoNotPlanToUse`, `AIWorkNotInWorkflow`. They come from one matrix question with 19 tasks.
- Routing: in the common population, 331 of 388 known AI users answered and none of the 119 known non-users did. The axis therefore describes AI users only. A blank answer is never read as "no".
- A task can have two statuses for the same person, mostly "Currently use AI" and "Expect to use AI more" (685 of 6,000 respondent-task pairs). Shares can add up to more than 100%.
- Denominator: for each task, the respondents who gave that task at least one status (308 to 327 without filters).
- Comparison groups, fixed before the test: 3 core coding tasks and 4 operations or communication tasks (see `CODING_TASKS` and `OPERATIONS_TASKS`).
- Experience bands for comparison: 0–10 years and 11 years or more, so that each band has enough answers. Unknown experience is left out of this comparison only.
- Charts need at least 20 answers (`MINIMUM_ANSWERS` in `src/ui.py`).

## Main result (no filters)

Current AI use: 65.9% on average for core coding tasks, 20.3% for operations and communication tasks. The gap holds in both experience bands, in the three largest roles, and when tasks outside the respondent's workflow are removed (67.7% against 24.8%).

## Session state

Widget keys: `axis_3_status`, `axis_3_top_n`, `axis_3_task`, `axis_3_compare`, `axis_3_roles`. Nothing else is stored, and no data is cached in this axis: it reuses `common_population()`.

## Limits

Volunteers who use AI, in France, in 2026 only. Self-reported use and expectations, not measured use. No claim about speed, quality or DINUM staff.
