"""Streamlit views for the AI trust and verification axis."""

import textwrap

import matplotlib.pyplot as plt
import streamlit as st

from axes.axis_4.analysis import ACTIONS, action_by_trust
from src.analysis.common import frequency_table
from src.ui import ACCENT, GREY, MINIMUM_ANSWERS, draw_frequency, population_caption, question_note


def render(population):
    with st.sidebar:
        st.header("Trust and verification filters")
        reported_users = st.checkbox("Only respondents who report using AI tools", key="axis_4_reported_users")

    scope = "AI use filter: all selected respondents"
    if reported_users:
        population = population.loc[population["ai_user"].eq(True)]
        scope = "AI use filter: reported current AI users"

    st.title("Axis 4 — Trust and verification")
    st.write("Which checks do people report before using AI-generated answers, and how do these checks vary with trust?")
    st.caption("Voluntary 2026 survey responses from people in France who code as their primary job. Selected after all filters: "
               f"n={len(population):,}.")

    comparison, overview = st.tabs(["Compare trust groups", "Question distributions"])
    with comparison:
        action = st.selectbox("Action before using an AI answer", ACTIONS, key="axis_4_action")
        render_comparison(population, action, scope)
    with overview:
        trust, trust_n = frequency_table(population, "AITrust")
        draw_frequency(population, trust, trust_n, "When respondents trust AI output", scope, top_n=6)
        question_note("AITrust")

        practices, practice_n = frequency_table(population, "AIWorkNext", multiple=True)
        draw_frequency(population, practices, practice_n, "Actions reported before using an AI answer", scope, top_n=8)
        question_note("AIWorkNext", multiple=True)


def render_comparison(population, action, scope):
    table, paired_n = action_by_trust(population, action)
    answered_n = int(table["answered"].sum())
    visible = table.loc[table["answered"].ge(MINIMUM_ANSWERS)]
    hidden = table.loc[table["answered"].lt(MINIMUM_ANSWERS)]
    caption = population_caption(
        population, answered_n, scope,
        f"Answered both questions: n={paired_n:,}. Each bar uses the denominator of its own trust group.",
    )
    if visible.empty:
        st.info(f"At least {MINIMUM_ANSWERS} usable paired answers are needed in a trust group to display its bar.")
    else:
        draw_comparison(visible, action, caption)

    st.caption(caption)
    if not hidden.empty:
        group_sizes = ", ".join(f"{row.trust_group} (n={row.answered:,})" for row in hidden.itertuples())
        st.caption(f"Groups below {MINIMUM_ANSWERS} usable answers: {group_sizes}.")

    with st.expander("How this comparison is calculated"):
        st.write(
            "The comparison uses respondents who answered both the trust and actions questions. "
            "It excludes the combined unsure or non-use trust option and anyone who selected non-use "
            "in the actions question. The two trust-for-many-tasks answers are combined."
        )
        st.write(
            "The survey allows several actions per respondent. A person can select “Use as-is” and "
            "also report checks. Differences between groups are descriptive and may reflect factors "
            "such as experience, task risk or team review policy."
        )
        if not visible.empty:
            st.dataframe(
                visible.rename(columns={
                    "trust_group": "Trust group",
                    "answered": "Group denominator",
                    "respondents": "Selected action",
                    "share_pct": "Share (%)",
                }).round({"Share (%)": 1}),
                hide_index=True,
                width="stretch",
            )


def draw_comparison(table, action, caption):
    footer = textwrap.fill(caption, 120)
    footer_bottom = 0.15
    footer_height = 0.16 * len(footer.splitlines())
    # Reserve room for the tick labels and axis title above the caption.
    plot_bottom = footer_bottom + footer_height + 0.70
    plot_height = max(1.30, 0.46 * len(table))
    figure_height = plot_bottom + plot_height + 0.45
    fig, ax = plt.subplots(figsize=(9, figure_height))
    fig.subplots_adjust(left=0.30, right=0.97, bottom=plot_bottom / figure_height,
                        top=1 - 0.45 / figure_height)
    colors = [ACCENT if group == "Trust when easy to verify" else GREY for group in table["trust_group"]]
    bars = ax.barh(table["trust_group"], table["share_pct"], color=colors, height=.56)
    values = [
        f"{row.share_pct:.1f}% ({row.respondents:,}/{row.answered:,})"
        for row in table.itertuples()
    ]
    ax.bar_label(bars, labels=values, padding=4, fontsize=9)
    ax.invert_yaxis()
    ax.set(title=action, xlabel="Share of usable answers in each trust group", xlim=(0, 130))
    ax.set_xticks(range(0, 101, 20), [f"{value}%" for value in range(0, 101, 20)])
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", alpha=.15)
    ax.set_axisbelow(True)

    fig.text(0.025, footer_bottom / figure_height, footer, fontsize=8, va="bottom")
    st.pyplot(fig)
    plt.close(fig)
