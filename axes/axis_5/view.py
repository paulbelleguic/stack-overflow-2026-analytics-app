"""Streamlit presentation for the training and support axis."""

from textwrap import fill

import matplotlib.pyplot as plt
import streamlit as st

from axes.axis_5.analysis import (
    adoption_priorities,
    learning_context,
    learning_methods,
    work_learning_by_experience,
)
from src.ui import ACCENT, MINIMUM_ANSWERS, draw_frequency, population_caption, question_note


def draw_experience_comparison(population, scope):
    comparison, unknown_experience = work_learning_by_experience(population)
    visible = comparison.loc[comparison["answered"].ge(MINIMUM_ANSWERS)]
    hidden = comparison.loc[comparison["answered"].lt(MINIMUM_ANSWERS)]
    caption = population_caption(
        population,
        int(visible["answered"].sum()),
        scope,
        f"Rates use known learning answers in each displayed group. "
        f"Unknown experience among respondents with a known learning answer: {unknown_experience:,}.",
    )
    st.subheader("Learning at work by professional experience")
    if not hidden.empty:
        sizes = ", ".join(f"{row.experience} (n={row.answered})" for row in hidden.itertuples())
        st.info(f"Groups with fewer than {MINIMUM_ANSWERS} learning answers are hidden: {sizes}.")
    if visible.empty:
        st.caption(caption)
        return

    fig, ax = plt.subplots(figsize=(9, 3.3))
    ax.barh(visible["experience"], visible["share_pct"], height=0.46, color=ACCENT)
    ax.invert_yaxis()
    for row in visible.itertuples():
        inside = row.share_pct >= 85
        ax.annotate(
            f"{row.share_pct:.1f}% ({row.at_work}/{row.answered})",
            (row.share_pct, row.experience),
            xytext=(-4 if inside else 4, 0),
            textcoords="offset points",
            ha="right" if inside else "left",
            va="center",
            color="white" if inside else "black",
        )
    ax.set(xlim=(0, 100), xticks=range(0, 101, 20), xlabel="Share who learned at work (%)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", alpha=0.15)
    ax.set_axisbelow(True)
    fig.text(0.02, 0.02, fill(caption, 120), fontsize=8, va="bottom")
    fig.tight_layout(rect=(0, 0.25, 1, 1))
    st.pyplot(fig)
    plt.close(fig)
    st.caption(caption)
    with st.expander("View experience group counts"):
        st.dataframe(
            visible.rename(columns={
                "experience": "Experience",
                "at_work": "Learned at work",
                "answered": "Answered LearnAI",
                "share_pct": "Share (%)",
            }).round({"Share (%)": 1}),
            hide_index=True,
            width="stretch",
        )


def render(population):
    st.title("Axis 5 — Training and support")
    st.caption("How developers learn AI skills and what they consider when adopting AI tools at work.")

    use_filter = st.sidebar.selectbox(
        "AI tool use",
        ["All respondents", "Users", "Non-users", "Unknown"],
        key="axis_5_ai_use",
    )
    if use_filter == "Unknown":
        population = population.loc[population["ai_user"].isna()]
    elif use_filter in {"Users", "Non-users"}:
        population = population.loc[population["ai_user"].eq(use_filter == "Users").fillna(False)]
    scope = f"AI tool use: {use_filter.lower()}"
    st.caption(f"{len(population):,} respondents after the common filters and AI tool use filter.")
    if population.empty:
        st.warning("No respondents match this selection. Change the AI tool use or common filters.")
        return

    context_tab, methods_tab, adoption_tab = st.tabs(
        ["Learning context", "Learning methods", "Adoption priorities"]
    )
    with context_tab:
        context, answered, learned, at_work = learning_context(population)
        if answered >= MINIMUM_ANSWERS:
            overall, workplace = st.columns(2)
            overall.metric("Learned AI in the past year", f"{learned / answered:.1%}", help=f"{learned:,} of {answered:,} answers")
            workplace.metric("Learned AI at work", f"{at_work / answered:.1%}", help=f"{at_work:,} of {answered:,} answers")
        st.write("Learning at work includes respondents who also learned on their own.")
        draw_experience_comparison(population, scope)
        draw_frequency(population, context, answered, "Where respondents learned AI", scope, top_n=4)
        question_note("LearnAI")

    with methods_tab:
        st.write("The survey asked this follow-up of respondents who reported learning AI in the past year.")
        methods, answered = learning_methods(population)
        draw_frequency(population, methods, answered, "Reported learning methods", scope, top_n=8)
        question_note("LearnAIHow", multiple=True)

    with adoption_tab:
        st.write("Respondents could select up to three priorities for adopting, keeping or expanding AI tool use at work.")
        priorities, answered = adoption_priorities(population)
        draw_frequency(population, priorities, answered, "Reported adoption priorities", scope, top_n=8)
        question_note("AIAdopt", multiple=True)

    with st.expander("Pilot implications from the full sample"):
        st.write(
            "Trial a practical guide alongside peer support and offer onboarding to early-career participants. "
            "Assess usefulness, cost and permitted data handling during the pilot. The survey describes reported "
            "behaviour and priorities among volunteers. The experience comparison can reflect differences in "
            "roles, employers or prior exposure."
        )
