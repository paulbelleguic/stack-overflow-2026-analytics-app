"""Axis 1 interface; pure calculations are kept in analysis.py."""
import textwrap

import matplotlib.pyplot as plt
import streamlit as st

from axes.axis_1.analysis import adoption_table, subgroup_comparison, with_career_groups
from src.ui import ACCENT, MINIMUM_ANSWERS, population_caption


def show_profile_chart(frame, column, title, scope):
    table = adoption_table(frame, column)
    if column == "Role":
        table = table.sort_values("answered_n", ascending=False)
    shown = table.loc[table.answered_n >= MINIMUM_ANSWERS]
    caption = population_caption(
        frame, int(shown.answered_n.sum()), scope,
        f"Each bar has its own answer denominator. Groups below {MINIMUM_ANSWERS} usable "
        f"answers are hidden. Unknown grouping values excluded: n={frame[column].isna().sum()}.",
    )
    if shown.empty:
        st.warning(f"No group has at least {MINIMUM_ANSWERS} usable AI-use answers.")
    else:
        plotted = shown.iloc[::-1]
        fig, ax = plt.subplots(figsize=(9, max(4, len(plotted) * .65 + 2)))
        labels = [textwrap.fill(str(label), 42) for label in plotted.index]
        bars = ax.barh(labels, plotted.use_pct.astype(float), color=ACCENT)
        ax.bar_label(bars, labels=[f"{p:.1f}% ({int(u)}/{n})" for p, u, n in
                                  zip(plotted.use_pct, plotted.users_n, plotted.answered_n)], padding=4)
        ax.set(xlim=(0, 118), xlabel="AI users / usable AI-use answers (%)", title=title)
        ax.spines[["top", "right"]].set_visible(False)
        fig.text(.02, .01, textwrap.fill(caption, 125), fontsize=8, va="bottom")
        fig.tight_layout(rect=(0, .24, 1, 1))
        st.pyplot(fig)
        plt.close(fig)
    st.caption(caption)
    with st.expander("Counts and answer coverage — " + title):
        st.dataframe(table[["selected_n", "answered_n", "users_n", "unknown_n", "answer_pct", "use_pct"]].round(1),
                     width="stretch")
        st.caption("All known groups are included in this table, even when hidden from the chart. "
                   "use_pct = users_n / answered_n × 100; answer_pct = answered_n / selected_n × 100.")


def render(population):
    st.title("Axis 1 — AI adoption and profiles")
    st.write("How does reported AI use vary by professional experience and role?")
    st.caption("Educational sponsor: a DINUM team planning an AI coding-assistant pilot. "
               "2026 respondents in France, coding as a primary part of the job, across industries. "
               "They are not a sample of DINUM staff.")

    employment = st.multiselect(
        "Employment (empty = all)", sorted(population.Employment.dropna().unique()),
        key="axis_1_employment", persist_state="session",
    )
    selected = population.loc[population.Employment.isin(employment)].copy() if employment else population.copy()
    if selected.empty:
        st.warning("No respondents match these filters. Clear a filter to continue.")
        return
    selected = with_career_groups(selected)
    scope = "Employment: " + (", ".join(employment) if employment else "all, including unanswered")
    known = selected.ai_user.dropna()
    metrics = st.columns(3)
    metrics[0].metric("Selected respondents", len(selected))
    metrics[1].metric("Usable AI-use answers", len(known))
    metrics[2].metric("Reported AI use", f"{known.mean():.1%}" if len(known) >= MINIMUM_ANSWERS else "Too few answers")
    st.caption(population_caption(selected, len(known), scope,
                                 f"AI users: n={int(known.sum())}; unknown AI use: n={selected.ai_user.isna().sum()}."))
    st.caption("AI use includes general-purpose chat tools as well as coding assistants. "
               "Missing or contradictory answers stay unknown, not non-use. "
               "Experience means total professional experience, not just coding experience.")

    st.subheader("1. Does reported use differ by experience?")
    grouping = st.selectbox(
        "Experience grouping", ["Two groups: 0–5 and 6+ years", "Five experience groups"],
        key="axis_1_experience_view", persist_state="session",
    )
    column = "career_group" if grouping.startswith("Two") else "experience_group"
    show_profile_chart(selected, column, "Reported AI use by experience", scope)
    comparison = adoption_table(selected, "career_group")
    enough = comparison.loc[comparison.answered_n >= MINIMUM_ANSWERS]
    if len(enough) == 2:
        gap = enough.loc["6+ years", "use_pct"] - enough.loc["0–5 years", "use_pct"]
        st.write(f"For the current selection, the difference (6+ minus 0–5 years) is **{gap:.1f} percentage points**.")
    else:
        st.caption("The two-group difference is hidden unless both groups have at least 20 usable answers.")

    st.subheader("2. Does the role mix matter?")
    show_profile_chart(selected, "Role", "Reported AI use by role", scope)
    st.write("Roles can differ in experience and work context. This comparison describes the selected respondents; "
             "it does not establish that a role causes AI use. Small roles remain visible in the counts table.")

    st.subheader("3. Check the same comparison within subgroups")
    st.write("Hypothesis: reported AI use is higher among respondents with 6+ years of experience than among those with 0–5 years. "
             "Repeat the comparison within full-stack developers and employed respondents.")
    checks = subgroup_comparison(selected)
    displayed = checks.copy()
    for label in ["0–5", "6+"]:
        displayed.loc[displayed[f"{label} answers n"] < MINIMUM_ANSWERS, f"{label} use (%)"] = float("nan")
    insufficient = (displayed["0–5 answers n"] < MINIMUM_ANSWERS) | (displayed["6+ answers n"] < MINIMUM_ANSWERS)
    displayed.loc[insufficient, "Difference (pp)"] = float("nan")
    st.dataframe(displayed[["Population", "Selected n", "0–5 answers n", "0–5 use (%)", "6+ answers n",
                            "6+ use (%)", "Difference (pp)"]].round(1), hide_index=True, width="stretch")
    st.caption(population_caption(selected, int(comparison.answered_n.sum()), scope,
                                 "Subgroups overlap; do not add their counts. Each rate uses its row's group answer count. "
                                 "Unknown experience is excluded. Rates below 20 answers are hidden; differences require both groups. "
                                 "Difference = 6+ minus 0–5, in percentage points."))
    st.write("If a difference becomes smaller in a subgroup, composition is one possible explanation. "
             "These separate checks do not adjust for all differences between respondents.")

    with st.expander("Could unknown AI-use answers change the result?"):
        st.dataframe(comparison[["selected_n", "answered_n", "unknown_n", "lower_pct", "upper_pct"]].round(1), width="stretch")
        st.caption(population_caption(selected, int(comparison.selected_n.sum()), scope,
                                     "Scenario denominators: all selected respondents in each known experience group, including unknown AI use."))
        st.write("The lower scenario treats every unknown AI-use answer as non-use; the upper treats every unknown as use. "
                 "These are extreme scenarios, not estimates or confidence intervals. Overlap means the ordering could "
                 "change if people with unknown answers behave differently.")

    st.subheader("What this means for the pilot")
    st.write("In the original unfiltered investigation, use was 78.8% (278/353) for 6+ years and 68.9% (93/135) for 0–5 years. "
             "The 9.9-point difference was smaller within full-stack developers (5.2 points) and employed respondents (7.6 points). "
             "Missing-answer scenarios overlapped. These findings describe the original population; the views above update with your filters.")
    st.info("Include early-career and experienced participants in the pilot, then check onboarding needs locally. "
            "Lower reported use is a question to investigate, not proof of a training need. "
            "The survey does not establish causal effects, productivity gains or adoption rates for DINUM staff.")
    with st.expander("Definitions and limitations"):
        st.write("AISelect allows multiple selections about current AI use at work. At least one recognised AI category "
                 "counts as use; explicit non-use alone is False. Unanswered, unrecognised and contradictory answers remain unknown. "
                 "Experience outside 0–80 years remains unknown under the common cleaning rule. Respondents are survey volunteers. "
                 "The hypothesis and experience threshold followed exploration of the same data. There is no 2025 comparison.")
