# Axis 5 — Training and support

**Owner:** Corentin Jourdan · **Branch:** `axis-5`

How do developers learn AI skills, and what should DINUM assess when piloting AI coding assistants? This axis compares learning at work by professional experience and explores reported learning methods and adoption priorities.

## Run and explore

From the [project root](../../README.md), install the locked dependencies, download the survey and start Streamlit.

```bash
uv sync --locked
uv run python scripts/download_data.py
uv run streamlit run app.py
```

Open [the app](http://localhost:8501) and select **Support** in the sidebar. The page has three tabs covering learning context, learning methods and adoption priorities. Filter by role, experience or declared AI tool use. The captions show the selected population and the answer count for each question.

To reproduce the comparisons, start JupyterLab from the project root and run [the exploration notebook](exploration.ipynb).

```bash
uv sync --locked --group exploration
uv run --locked --group exploration jupyter lab
```

## Population and denominators

The shared population contains 628 volunteers in France who said that coding is a primary part of their job. The counts below are for the unfiltered selection. [Stack Overflow Developer Survey 2026](https://survey.stackoverflow.co/2026) · [Archived questionnaire and routing](https://github.com/StackExchange/Survey/blob/releases/2026/questions/survey.yaml)

| Survey field | Calculation | Answers |
| --- | --- | ---: |
| `LearnAI` | Learning at work combines respondents who learned at work only and those who learned both at work and on their own. | 628 |
| `LearnAIHow` | Learners could select several methods. Each percentage uses the learners who answered this follow-up. | 434 |
| `AIAdopt` | Respondents could select up to three adoption priorities. Each percentage uses the respondents to this question, including those who selected “Not sure”. | 337 |

The experience comparison uses respondents with known learning answers and known experience, leaving 21 people with unknown experience in the overall summaries only. Rates are calculated within each experience group. A chart or experience group requires at least 20 answers to display. Missing answers stay unknown, and each person counts once per selected choice. Percentages for multiple-choice questions can add up to more than 100%.

## Findings for the pilot

- **Learning at work** was reported by **40.6%** of respondents with 0–5 years of experience (69/170) and **62.2%** of those with 6–80 years (272/437). The same direction appears among full-stack developers.
- **Technical documentation** (201/434, 46.3%) and **colleagues or on-the-job training** (198/434, 45.6%) were the two most reported learning methods.
- **Useful and accurate results** (101/337, 30.0%), **price relative to value** (90/337, 26.7%) and **security and privacy** (86/337, 25.5%) were the three leading substantive adoption factors.

The pilot could trial a practical guide and peer support, with onboarding for early-career participants. It could also agree on criteria for usefulness, cost and permitted data handling. This is a voluntary survey of reported behaviour across industries. Differences in role, employer and prior exposure could contribute to the observed gap, and the pilot would need to measure the effectiveness of its training directly.

## Files

| File | Role |
| --- | --- |
| [exploration.ipynb](exploration.ipynb) | Question, hypothesis, comparisons and independent checks against the source categories |
| [analysis.py](analysis.py) | Calculates counts, rates and experience comparisons independently of Streamlit |
| [view.py](view.py) | Renders the tabs and applies the axis-specific AI-use filter |
| [5_Support.py](../../pages/5_Support.py) | Opens the axis in Streamlit using the shared filtered population |
