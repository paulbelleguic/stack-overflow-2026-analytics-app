# Axis 1 — AI adoption and profiles

Owner: Paul

## Question and purpose
How does reported AI use vary by professional experience and role?
For the educational DINUM pilot, identify profiles to include
and possible onboarding needs to investigate.

## Data and method
- Stack Overflow Developer Survey 2026.
- Population: 628 respondents in France who code as a primary job activity.
- AI use includes coding assistants and other AI tools.
- Compare 0–5 years with 6+ years of professional experience.
- Repeat the comparison among full-stack developers and employed respondents.
- Missing and contradictory AI-use answers remain unknown.

## Findings and limits
Reported use is 68.9% (93/135) for 0–5 years and 78.8% (278/353)
for 6+ years: a difference of 9.9 percentage points.
The difference is smaller in both subgroup checks.
Unknown answers could change the pattern. Results do not establish
causal effects or represent DINUM staff.

## Files
- exploration.ipynb: exploration, hypothesis, comparisons and limitations.
- analysis.py: calculations shared by the notebook and app.
- view.py: filters, charts and comparison tables.
- ../../pages/1_Adoption.py: Streamlit page entry point.
- __init__.py: makes the axis importable.

## Run
From the repository root, follow the main README for data and dependencies.
- App: `uv run streamlit run app.py`, then open **Adoption**.
- Notebook dependencies: `uv sync --locked --group exploration`
- Jupyter: `uv run --group exploration jupyter lab`

The page has employment and experience-grouping controls.
Common role and experience filters also apply. Charts show population
and denominators; groups below 20 usable answers are hidden from charts.
