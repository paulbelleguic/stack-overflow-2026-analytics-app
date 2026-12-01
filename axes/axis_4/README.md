# Axis 4 — Trust and verification

Which checks do respondents report before using an AI-generated answer, and how do those checks vary with trust? For the DINUM pilot, we examined whether people who trust AI when the output is easy to verify report checking answers against the existing codebase more often than people who trust AI for many tasks.

## Run and explore

Follow the [project setup](../../README.md#run-from-a-fresh-clone-in-wsl), start Streamlit, and select **Verification** in the sidebar. Use **Compare trust groups** to change the action shown and **Question distributions** to see the answers to each question. The shared role and experience filters apply to both views. The axis also lets you restrict the sample to people who report current AI use.

To rerun the analysis, run these commands from the repository root and open [the notebook](exploration.ipynb) in JupyterLab.

```bash
uv sync --locked --group exploration
uv run --locked --group exploration jupyter lab
```

## Population and denominators

The shared population contains 628 volunteers from the Stack Overflow Developer Survey 2026 in France who said coding is a primary part of their job. Without filters, 388 answered the trust question (`AITrust`), 355 reported actions (`AIWorkNext`), and 389 described their overall attitude to AI (`AISentiment`, used for context in the notebook).

All 355 people who reported actions also answered the trust question. The paired comparison retains 346 after excluding ambiguous trust answers and explicit non-use responses. It combines the two answers that express trust for many tasks. For each bar, divide the number of people selecting the action by the number of usable paired answers in that trust group. A group needs 20 usable answers to display a bar. Respondents can report several actions, including both using an answer as-is and checking it.

## Finding and limits

With no filters, **123 of 174 respondents (70.7%)** who trust AI when the output is easy to verify reported checking it against the codebase. Among respondents who trust AI for many tasks, **35 of 68 (51.5%)** reported that check. The gap of about **19 percentage points** had the same direction in both experience bands and among reported current AI users.

The DINUM pilot could trial a codebase-context check and observe how people apply it to representative tasks. The survey captures self-reported practices among volunteers. Differences in role, task risk or team review policy could contribute to the observed gap.

## Files and data flow

| File | Responsibility |
| --- | --- |
| [exploration.ipynb](exploration.ipynb) | Executed exploration, hypothesis, comparison and subgroup checks |
| [analysis.py](analysis.py) | `action_by_trust` computes group counts and shares without Streamlit |
| [view.py](view.py) | `render` applies the axis controls and shows charts, counts and captions |
| [4_Verification.py](../../pages/4_Verification.py) | Streamlit page that calls the shared population helper and passes the result to the axis view |

The axis reuses the [shared data cache](../../src/cache.py) for the prepared population and question schema. Streamlit keeps the axis widget values under `axis_4_reported_users` and `axis_4_action`. The summaries are recomputed when filters or the selected action change.
