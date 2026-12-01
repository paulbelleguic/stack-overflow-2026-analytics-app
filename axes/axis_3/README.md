# Axis 3: AI and tasks

In this axis, I look at which tasks French developers already do with AI, which ones they want to do more with AI, and which ones they don't want to use AI for. The goal is to help DINUM choose which tasks to start with in their pilot.

## Files

My exploration is in `exploration.ipynb`. In this notebook, I start with my question, then I write what I notice, I make a hypothesis and I test it. The calculations are in `analysis.py`, which only uses pandas and not Streamlit. The display is in `view.py`, with the `render(population)` function that shows the filters, the charts and the captions. Finally, `pages/3_Tasks.py` adds the page to the app: it gets the common population and calls `render`.

## Data and choices

I use five columns: `AIWorkCurrentlyUse`, `AIWorkExpectMore`, `AIWorkExpectLess`, `AIWorkDoNotPlanToUse` and `AIWorkNotInWorkflow`. They all come from the same question in the survey, which has a list of 19 tasks.

When I explored the data, I saw that only AI users answered this question. In our population, 331 of the 388 AI users answered it, and none of the 119 non-users did. So this axis is only about people who use AI, and an empty answer does not mean "no".

I also saw that one person can give two answers for the same task, for example "I use AI for this" and "I want to use it more". This happens in 685 of the 6,000 person-task pairs, so the percentages can add up to more than 100%. For each task, I divide by the number of people who answered for that task, which is between 308 and 327 without filters.

To test my hypothesis, I chose two groups of tasks before looking at the results: three coding tasks (writing code, debugging and writing tests) and four operations or communication tasks (deploying, setting up environments, writing tickets and writing emails). To compare by experience, I made two groups, 0–10 years and 11 years or more, so that each group has enough people. People with unknown experience are not in this comparison. A chart is only shown when there are at least 20 answers (`MINIMUM_ANSWERS` in `src/ui.py`).

## Main result

Without filters, about 66% of people use AI for coding tasks, but only about 20% use it for operations and communication tasks. I checked whether this gap changes with experience or role, and it stays big. I also removed the tasks that are not part of people's work, and the gap is still there (68% against 25%).

## Session state

My filters use the keys `axis_3_status`, `axis_3_top_n`, `axis_3_task`, `axis_3_compare` and `axis_3_roles`. I don't cache any data in this axis, because I just use `common_population()`.

## Limits

The people who answered are volunteers who use AI, in France, in 2026. Their answers show what they say they do, not what they really do. These results do not show that AI makes the work faster or better, and they tell us nothing about DINUM's own staff.