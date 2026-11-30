"""Axis 3 page: filters, charts and captions. Calculations live in analysis.py."""
import textwrap

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from axes.axis_3.analysis import (
    CODING_TASKS,
    OPERATIONS_TASKS,
    STATUSES,
    coding_vs_operations,
    compare_groups,
    experience_band,
    matrix_respondents,
    status_ranking,
    task_profile,
)
from src.ui import ACCENT, GREY, MINIMUM_ANSWERS, draw_frequency, population_caption, question_note

SCOPE = "Axis 3 · respondents who rated at least one task · each task has its own denominator"
COLOURS = [ACCENT, GREY, "#E0A458"]


def percent(value):
    return "Not available" if pd.isna(value) else f"{value:.0f}%"


def render(frame):
    st.header("Axis 3 — Which tasks do developers already do with AI?")
    st.write(
        "Question for the pilot: which tasks should the DINUM pilot start with, "
        "and which tasks are unlikely to use AI soon?"
    )
    st.caption(
        "This survey question was only shown to respondents who use AI tools. "
        "People who do not use AI are not included in the charts on this page."
    )

    n_matrix = matrix_respondents(frame)
    if n_matrix < MINIMUM_ANSWERS:
        st.warning(f"Only {n_matrix} selected respondents rated these tasks; at least {MINIMUM_ANSWERS} are required.")
        st.caption(population_caption(frame, n_matrix, SCOPE))
        return

    gap = coding_vs_operations(frame)
    left, middle, right = st.columns(3)
    left.metric("Respondents who rated tasks", f"{n_matrix:,}")
    middle.metric("Current AI use: core coding tasks", percent(gap["coding_pct"]))
    right.metric("Current AI use: operations and communication", percent(gap["operations_pct"]))
    st.caption(
        "Averages of task shares. Core coding: " + "; ".join(CODING_TASKS) + ". "
        "Operations and communication: " + "; ".join(OPERATIONS_TASKS) + ". "
        + population_caption(frame, n_matrix, SCOPE)
    )

    st.subheader("1. Tasks ranked by status")
    status = st.selectbox("Status", STATUSES, key="axis_3_status")
    top_n = st.slider("Number of tasks shown", 5, 19, 10, key="axis_3_top_n")
    ranking = status_ranking(frame, status)
    draw_frequency(frame, ranking, n_matrix, f"Tasks ranked by status: {status}", SCOPE, top_n=top_n)
    st.caption(
        f"Each task has its own denominator: between {int(ranking['rated'].min()):,} and "
        f"{int(ranking['rated'].max()):,} respondents gave it a status (column 'rated' in the table)."
    )
    question_note("AIWorkCurrentlyUse", multiple=True)

    st.subheader("2. All statuses for one task")
    task = st.selectbox("Task", sorted(ranking["answer"]), key="axis_3_task")
    profile, rated = task_profile(frame, task)
    draw_frequency(frame, profile, rated, textwrap.shorten(task, 70), SCOPE + " · one task", top_n=5)
    st.caption(
        "A respondent can select two statuses for the same task, for example 'Currently use AI' "
        "and 'Expect to use AI more'. Shares can add up to more than 100%."
    )

    st.subheader("3. Compare groups")
    choice = st.radio("Compare by", ["Experience", "Role"], horizontal=True, key="axis_3_compare")
    if choice == "Experience":
        groups = experience_band(frame)
        note = "Experience bands: 0–10 years and 11 years or more. Unknown experience is left out."
    else:
        roles = [
            role for role in frame["Role"].value_counts().index
            if matrix_respondents(frame.loc[frame["Role"].eq(role)]) >= MINIMUM_ANSWERS
        ]
        selected = st.multiselect(
            f"Roles to compare (at least {MINIMUM_ANSWERS} respondents each, up to 3)",
            roles, default=roles[:2], max_selections=3, key="axis_3_roles",
        )
        groups = frame["Role"].where(frame["Role"].isin(selected))
        note = "Only the selected roles are compared."
    shares, sizes = compare_groups(frame, groups, status)
    kept = [group for group, size in sizes.items() if size >= MINIMUM_ANSWERS]
    if len(kept) < 2:
        st.info(f"At least two groups with {MINIMUM_ANSWERS} or more respondents are needed for this comparison.")
    else:
        tasks = ranking["answer"].head(top_n).tolist()
        draw_comparison(frame, shares[kept], {group: sizes[group] for group in kept}, status, tasks, note)

    st.subheader("What this suggests for the pilot")
    st.write(
        f"With the current filters, current AI use is on average {percent(gap['coding_pct'])} for core coding tasks "
        f"and {percent(gap['operations_pct'])} for operations and communication tasks. "
        "A first pilot could focus on code generation, debugging and tests, where use is already common, "
        "and treat deployment and communication tasks as a later step."
    )
    st.caption(
        "These are self-reported answers from volunteers who use AI. They do not show that AI makes these tasks "
        "faster or better, and they do not describe all French developers or DINUM staff."
    )


def draw_comparison(frame, shares, sizes, status, tasks, note):
    data = shares.reindex(tasks).iloc[::-1]
    n_groups = len(data.columns)
    height = 0.8 / n_groups
    fig_height = max(3.6, len(data) * 0.75 + 1)
    fig, ax = plt.subplots(figsize=(9, fig_height))
    for i, group in enumerate(data.columns):
        positions = [row + (n_groups - 1 - i) * height for row in range(len(data))]
        ax.barh(positions, data[group], height=height, color=COLOURS[i % len(COLOURS)],
                label=f"{group} (n={sizes[group]:,})")
    centres = [row + height * (n_groups - 1) / 2 for row in range(len(data))]
    ax.set_yticks(centres, [textwrap.fill(task, 44) for task in data.index])
    ax.set(xlim=(0, 100), xlabel=f"{status} (% of respondents who rated the task)",
           title=f"{status} by group")
    ax.legend(frameon=False, loc="lower right")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", alpha=0.15)
    ax.set_axisbelow(True)
    caption = population_caption(frame, sum(sizes.values()), SCOPE, note)
    fig.text(0.02, 0.01, textwrap.fill(caption, 130), fontsize=8, va="bottom")
    fig.tight_layout(rect=(0, 0.9 / fig_height, 1, 1))
    st.pyplot(fig)
    plt.close(fig)
    st.caption(caption)
    with st.expander("View the comparison table"):
        st.dataframe(shares.round(1), width="stretch")
