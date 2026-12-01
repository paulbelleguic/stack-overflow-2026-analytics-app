"""Summarise reported checks by trust condition without Streamlit."""

import pandas as pd

from src.analysis.common import valid_answers

TRUST_LABELS = {
    "I trust it when I can easily verify the output": "Trust when easy to verify",
    "I trust it for many tasks, but not important work decisions": "Trust for many tasks",
    "I trust it for many tasks, including important work decisions": "Trust for many tasks",
    "I trust it for low-risk work tasks only": "Trust for low-risk tasks only",
    "I do not trust it for most work tasks": "Distrust for most tasks",
}
TRUST_GROUPS = list(dict.fromkeys(TRUST_LABELS.values()))

ACTIONS = (
    "Compare against codebase context",
    "Run it locally",
    "Inspect tests/security implications",
    "Read official docs",
    "Search Stack Overflow",
    "Ask a coworker",
    "Use as-is",
)
NON_USE = "I do not use AI tools."


def action_by_trust(population, action):
    """Return one row per trust group and the count that answered both questions.

    Use interpretable trust answers and exclude explicit non-use in AIWorkNext.
    Each group denominator includes everyone remaining in that group, whether
    or not they selected the requested action.
    """
    if action not in ACTIONS:
        raise ValueError(f"Unknown verification action: {action}")

    answered_both = valid_answers(population, "AITrust") & valid_answers(population, "AIWorkNext")
    pairs = population.loc[answered_both, ["AITrust", "AIWorkNext"]].copy()
    pairs["trust_group"] = pairs["AITrust"].map(TRUST_LABELS)
    choices = pairs["AIWorkNext"].str.split(";").map(
        lambda values: {value.strip() for value in values if value.strip()}
    )
    usable = pairs["trust_group"].notna() & choices.map(lambda values: bool(values) and NON_USE not in values)
    selected_action = choices.loc[usable].map(lambda values: action in values)

    table = (
        pd.DataFrame({"trust_group": pairs.loc[usable, "trust_group"], "selected_action": selected_action})
        .groupby("trust_group")["selected_action"]
        .agg(answered="size", respondents="sum")
        .reindex(TRUST_GROUPS, fill_value=0)
        .astype(int)
    )
    table["share_pct"] = table["respondents"].div(table["answered"].where(table["answered"].gt(0))) * 100
    return table.reset_index(), len(pairs)
