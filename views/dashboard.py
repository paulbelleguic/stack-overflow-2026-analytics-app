"""Pilot recommendation and headline results across the five axes."""

import streamlit as st

from axes.axis_1.analysis import adoption_table, with_career_groups
from axes.axis_2.analysis import USED, WANTED, tool_ranking
from axes.axis_3.analysis import CODING_TASKS, OPERATIONS_TASKS, coding_vs_operations, task_summary
from axes.axis_4.analysis import action_by_trust
from axes.axis_5.analysis import learning_methods
from src.cache import get_population
from src.ui import MINIMUM_ANSWERS


def render(frame):
    st.header("Start with coding tasks and verify the outputs")
    st.write(
        "Compare assistants on representative coding tasks, check outputs against the codebase, "
        "and give participants a practical guide and peer support."
    )
    st.caption("Pilot recommendation based on the full survey selection.")

    st.subheader("What the survey shows")
    st.caption(
        "France · 2026 · volunteers who code as a primary part of their job · "
        f"{len(frame):,} selected / {len(get_population()):,} eligible before filters. "
        "The figures below follow the sidebar filters."
    )

    adoption, tools, tasks = st.columns(3)
    with adoption.container(border=True, height="stretch"):
        st.markdown("#### Adoption")
        st.write("Reported AI use by experience")
        show_adoption(frame)
        st.page_link("pages/1_Adoption.py", label="Explore adoption")
    with tools.container(border=True, height="stretch"):
        st.markdown("#### Tools")
        st.write("Most selected coding assistants")
        show_tools(frame)
        st.page_link("pages/2_Tools.py", label="Explore tools")
    with tasks.container(border=True, height="stretch"):
        st.markdown("#### Tasks")
        st.write("Average reported AI use per task")
        show_tasks(frame)
        st.page_link("pages/3_Tasks.py", label="Explore tasks")

    verification, training = st.columns(2)
    with verification.container(border=True, height="stretch"):
        st.markdown("#### Verification")
        st.write("Checking answers against the codebase, by trust group")
        show_verification(frame)
        st.page_link("pages/4_Verification.py", label="Explore verification")
    with training.container(border=True, height="stretch"):
        st.markdown("#### Training")
        st.write("Two ways respondents learned AI skills")
        show_training(frame)
        st.page_link("pages/5_Support.py", label="Explore training and support")


def show_share(label, share, count, answered):
    count, answered = int(count), int(answered)
    if answered < MINIMUM_ANSWERS:
        st.write(label)
        st.caption(f"Too few answers (n={answered:,})")
        return
    st.markdown(f"**{share:.1f}%** · {label}")
    st.caption(f"{count:,} of {answered:,} answers")


def show_adoption(frame):
    groups = ["0–5 years", "6+ years"]
    table = adoption_table(with_career_groups(frame), "career_group")
    for group, row in table.reindex(groups, fill_value=0).iterrows():
        show_share(group, row.use_pct, row.users_n, row.answered_n)


def show_tools(frame):
    for label, field in [("Used in the past year", USED), ("Wanted in the next 6 months", WANTED)]:
        table, answered = tool_ranking(frame, field)
        if table.empty or answered < MINIMUM_ANSWERS:
            st.write(label)
            st.caption(f"Too few answers (n={answered:,})")
            continue
        top = table.iloc[0]
        leaders = table.loc[table["respondents"].eq(top.respondents), "answer"].tolist()
        st.markdown(f"**{', '.join(leaders)}** · {label}")
        st.caption(f"{top.respondents:,} of {answered:,} answers")


def show_tasks(frame):
    averages = coding_vs_operations(frame)
    denominators = task_summary(frame).set_index("task")["rated"]
    groups = [
        ("Core coding (3 tasks)", CODING_TASKS, averages["coding_pct"]),
        ("Operations and communication (4 tasks)", OPERATIONS_TASKS, averages["operations_pct"]),
    ]
    for label, tasks, average in groups:
        counts = denominators.reindex(tasks, fill_value=0)
        low, high = int(counts.min()), int(counts.max())
        base = f"n={low:,}" if low == high else f"n={low:,}–{high:,}"
        if low < MINIMUM_ANSWERS:
            st.write(label)
            st.caption(f"Too few answers for at least one task ({base} per task)")
            continue
        st.markdown(f"**{average:.1f}%** · {label}")
        st.caption(f"{base} respondents per task")


def show_verification(frame):
    table, _ = action_by_trust(frame, "Compare against codebase context")
    groups = ["Trust when easy to verify", "Trust for many tasks"]
    for group, row in table.set_index("trust_group").loc[groups].iterrows():
        show_share(group, row.share_pct, row.respondents, row.answered)


def show_training(frame):
    table, answered = learning_methods(frame)
    methods = {
        "Technical documentation (is generated for/by the tool or system)": "Technical documentation",
        "Colleague or on-the-job training": "Colleagues or on-the-job training",
    }
    for method, row in table.set_index("answer").reindex(methods, fill_value=0).iterrows():
        show_share(methods[method], row.share_pct, row.respondents, answered)
