# Stack Overflow 2026 Analytics App

This interactive dashboard explores how developers in France use AI at work, what they trust and what support they need. The project is an educational case for a DINUM team planning an AI coding-assistant pilot.

**Pilot question:** Which uses, tools, verification practices and training needs should the team prioritise? The dashboard suggests including a verification step alongside access to tools, then evaluating that step during the pilot.

## Run from a fresh clone in WSL

Install Git and [uv](https://docs.astral.sh/uv/getting-started/installation/). On Windows, open Ubuntu with `wsl -d Ubuntu` and work in your Linux home directory. The project uses Python 3.12, which uv can install when needed.

```bash
mkdir -p ~/projects
cd ~/projects
git clone https://github.com/paulbelleguic/stack-overflow-2026-analytics-app.git
cd stack-overflow-2026-analytics-app
uv sync --locked
uv run --locked python scripts/download_data.py
uv run --locked streamlit run app.py
```

Open [the dashboard](http://localhost:8501) in your browser. Use the sidebar to switch pages. Stop the server with `Ctrl+C`. The two official CSVs take about 123 MB and are downloaded to the Git-ignored folder `data/raw/2026/`.

## Explore the dashboard and five axes

The sidebar filters by role and professional experience. Each axis adds controls suited to its question. Figures show the population, year and answer counts used for their calculations.

| Page | Question | Documentation | Exploration |
| --- | --- | --- | --- |
| Adoption | How does reported AI use vary by experience and role? | [Guide](axes/axis_1/README.md) | [Notebook](axes/axis_1/exploration.ipynb) |
| Tools | Which assistants have respondents used, and which do they want to try? | [Guide](axes/axis_2/README.md) | [Notebook](axes/axis_2/exploration.ipynb) |
| Tasks | Which tasks do respondents use AI for, expect to use it more for, or plan to keep without AI? | [Guide](axes/axis_3/README.md) | [Notebook](axes/axis_3/exploration.ipynb) |
| Verification | Which checks do respondents report before using AI-generated answers, and how do these vary with trust? | [Guide](axes/axis_4/README.md) | [Notebook](axes/axis_4/exploration.ipynb) |
| Support | How do respondents learn AI skills, and what would help them adopt AI at work? | [Guide](axes/axis_5/README.md) | [Notebook](axes/axis_5/exploration.ipynb) |

To rerun the notebooks, start JupyterLab from the repository root. The [shared audit notebook](notebooks/00_shared_audit.ipynb) explains the population and response coverage.

```bash
uv sync --locked --group exploration
uv run --locked --group exploration jupyter lab
```

To regenerate [the data audit](docs/DATA_AUDIT.md), run `uv run --locked python scripts/audit_data.py`. The command rewrites that report.

## Data and interpretation

The eligible population is **628 respondents in France who said coding is a primary part of their job**, out of 794 respondents in France and 30,903 overall. Participants volunteered for the 2026 online survey and span multiple industries. The results describe their reported behaviour and perceptions. They provide exploratory evidence for the pilot, with limited scope for generalising to the French developer workforce or DINUM staff.

Each question or comparison uses its own denominator. Missing responses remain unknown. Multiple-choice shares may total more than 100% because a respondent can select several options. The analysis covers 2026. A future comparison with 2025 would require documented harmonisation of the questions and answers. [Data method](docs/DATA_METHOD.md) · [2025 harmonisation policy](docs/HARMONISATION.md)

## Architecture

```text
Official response and schema CSVs
  → download, validate and load
  → prepare and cache the shared population
  → apply shared filters and page controls
  → compute summaries
  → render the dashboard and five axis pages
```

| Responsibility | Files and functions |
| --- | --- |
| Download and load | [`src/data.py`](src/data.py) downloads missing files with `ensure_data` and reads them with `load_responses` and `load_schema`. |
| Prepare and filter | [`src/population.py`](src/population.py) defines the scope and derived variables in `prepare_population`. [`src/filters.py`](src/filters.py) applies the role and experience selections. |
| Cache and controls | [`src/cache.py`](src/cache.py) caches the prepared population and question schema with `@st.cache_data`. [`src/ui.py`](src/ui.py) exposes the shared controls through `common_population`. |
| Analyse | [`src/analysis/common.py`](src/analysis/common.py) provides shared frequencies and rates. Each axis's `analysis.py` handles its own calculations independently of Streamlit. |
| Render | [`app.py`](app.py) opens the [main dashboard](views/dashboard.py). The five entries in [`pages/`](pages/) load the shared population and call the corresponding `view.py`. |

Streamlit keeps the shared role and experience choices in the browser session under `global_roles` and `global_experience`. Axis widgets use their own keys. Raw responses stay in the data layer, and views recompute their summaries when filters change.

## Group submission

The group submits the repository link and two screenshots from the integrated app, one of the main dashboard and one of any axis. See the [submission checklist](docs/SUBMISSION.md) for the trainer access and presentation requirements.

## Source and licence

Data comes from the **Stack Overflow Developer Survey 2026**. The survey data is licensed under ODbL 1.0 and its contents under DbCL 1.0. [Published results](https://survey.stackoverflow.co/2026) · [Official data archive](https://github.com/StackExchange/Survey/tree/main/packages/archive/2026)
