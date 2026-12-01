# Axis 2 — AI tools · Simon

Which AI assistants do respondents use, and which would they like to use next? For the DINUM pilot, this axis compares reported use during the past year with preferences for the next six months.

## Run and explore

Follow the [project setup](https://github.com/paulbelleguic/stack-overflow-2026-analytics-app/blob/axis-2/README.md#run-from-a-fresh-clone-in-wsl) using the `axis-2` branch. Start Streamlit and select **Tools** in the sidebar.

Use **Number of tools shown** to adjust the rankings. **Basis for both rankings** switches between separate answer bases and respondents who answered both lists. The shared role and experience filters apply to the page.

To explore the analysis, run these commands from the repository root:

```bash
git switch axis-2
uv sync --locked --group exploration
uv run --locked --group exploration jupyter lab
```

Open `axes/axis_2/exploration.ipynb` and run the cells in order.

## Population and denominators

The shared population contains **628 volunteers** from the Stack Overflow Developer Survey 2026 in France who said coding is a primary part of their job.

Without filters, **334** answered the past-use list, **201** answered the wanted-tools list, and **190** answered both.

Each ranking uses the number of people who answered its question. The paired comparison uses only people who answered both lists. Multiple selections are possible, so percentages can exceed 100% in total. Empty answers remain unknown.

## Findings and limits

**Claude Code** leads both lists: **222/334** for past use and **143/201** for wanted tools. **Copilot** follows with **192/334** and **62/201**.

Among the 190 paired respondents, **Cursor** ranks third for past use (50), while **Codex** ranks third for wanted tools (39). Overall, **230/334 respondents (68.9%)** reported at least two assistants during the year.

The DINUM pilot could examine these tools on representative tasks. These answers do not measure tool quality, growth or simultaneous use. The respondents do not represent all French developers or DINUM staff.

## Files and data flow

| File | Responsibility |
|---|---|
| `axes/axis_2/exploration.ipynb` | Exploration, comparisons and conclusions |
| `axes/axis_2/analysis.py` | Rankings, paired comparison and tool counts |
| `axes/axis_2/view.py` | Controls, charts and CSV export |
| `pages/2_Tools.py` | Streamlit page for this axis |
| `axes/axis_2/test_analysis.py` | Tests of the calculations |

The axis reuses the shared data cache and population filters. Results are recomputed when selections change. Model providers are displayed separately from assistants.
